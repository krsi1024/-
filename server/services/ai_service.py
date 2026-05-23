import json
import base64
from openai import OpenAI
from flask import current_app

def recognize_spot(image_path, spot_names):
    api_key = current_app.config['DASHSCOPE_API_KEY']
    client = OpenAI(
        api_key=api_key,
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )

    spot_list_str = "、".join(spot_names)
    prompt = (
        f"你是一个舟山旅游景点识别专家。请识别图片中的景点。"
        f"只能从以下候选景点中选择：【{spot_list_str}】。"
        f"请严格按照JSON格式返回：{{\"spot_name\": \"识别到的景点名称\", \"confidence\": 0.9}}。"
        f"如果无法识别或图片中不包含任何候选景点，返回：{{\"spot_name\": null, \"confidence\": 0}}。"
        f"只返回JSON，不要返回其他内容。"
    )

    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    ext = image_path.rsplit(".", 1)[-1].lower()
    mime = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "gif": "image/gif", "webp": "image/webp"}.get(ext, "image/jpeg")
    data_url = f"data:{mime};base64,{b64}"

    response = client.chat.completions.create(
        model="qwen-vl-plus",
        messages=[{
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": data_url}},
                {"type": "text", "text": prompt}
            ]
        }]
    )

    result_text = response.choices[0].message.content.strip()
    if result_text.startswith("```"):
        result_text = result_text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()

    try:
        return json.loads(result_text)
    except json.JSONDecodeError:
        return {"spot_name": None, "confidence": 0, "raw": result_text}
