from app import create_app
from models import db, Spot, TourRoute, Food

app = create_app()

spots_data = [
    {
        'name': '普陀山',
        'description': '中国四大佛教名山之一，观音菩萨道场，拥有千年古刹和秀丽海岛风光。',
        'longitude': 122.3847,
        'latitude': 29.9853,
        'category': '佛教文化',
        'opening_time': '06:00',
        'closing_time': '18:00',
        'crowd_level': 5,
    },
    {
        'name': '朱家尖',
        'description': '国家级风景名胜区，以十里金沙、观音文化和海岛风光著称。',
        'longitude': 122.3906,
        'latitude': 29.8917,
        'category': '海滩沙滩',
        'opening_time': '07:00',
        'closing_time': '18:00',
        'crowd_level': 4,
    },
    {
        'name': '东极岛',
        'description': '中国最东端的住人岛屿，电影《后会无期》取景地，日出观赏胜地。',
        'longitude': 122.7028,
        'latitude': 30.0978,
        'category': '海岛风光',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 2,
    },
    {
        'name': '嵊泗列岛',
        'description': '全国唯一的列岛型国家级风景名胜区，碧海蓝天，渔村风情浓郁。',
        'longitude': 122.4512,
        'latitude': 30.7267,
        'category': '海岛风光',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 3,
    },
    {
        'name': '桃花岛',
        'description': '金庸笔下桃花岛原型，集海岛风光、武侠文化、佛教文化于一体。',
        'longitude': 122.2167,
        'latitude': 29.8500,
        'category': '武侠文化',
        'opening_time': '07:30',
        'closing_time': '17:00',
        'crowd_level': 3,
    },
    {
        'name': '定海古城',
        'description': '中国唯一的海岛历史文化名城，拥有千年历史古街和鸦片战争遗址。',
        'longitude': 122.1067,
        'latitude': 30.0186,
        'category': '历史文化',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 2,
    },
    {
        'name': '沈家门渔港',
        'description': '世界三大群众渔港之一，夜排档闻名遐迩，体验最地道的舟山海鲜。',
        'longitude': 122.2975,
        'latitude': 29.9539,
        'category': '渔港风情',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 4,
    },
    {
        'name': '花鸟岛',
        'description': '嵊泗列岛最北端的小岛，拥有亚洲第二大灯塔，荧光海奇观令人向往。',
        'longitude': 122.6717,
        'latitude': 30.8450,
        'category': '海岛风光',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 1,
    },
    {
        'name': '岱山岛',
        'description': '蓬莱仙岛传说发源地之一，拥有鹿栏晴沙等著名景点，盐文化底蕴深厚。',
        'longitude': 122.2042,
        'latitude': 30.2439,
        'category': '海岛风光',
        'opening_time': '00:00',
        'closing_time': '23:59',
        'crowd_level': 2,
    },
    {
        'name': '秀山岛',
        'description': '以滑泥主题公园闻名，是体验海岛休闲和泥地运动的好去处。',
        'longitude': 122.1833,
        'latitude': 30.1500,
        'category': '休闲度假',
        'opening_time': '08:00',
        'closing_time': '17:00',
        'crowd_level': 1,
    },
]

routes_data = [
    {
        'name': '经典佛教文化之旅',
        'description': '感受普陀山千年佛教文化，游览朱家尖金沙海滩，体验舟山最经典的旅游线路。',
        'route_type': '文化游',
        'spot_names': ['普陀山', '朱家尖', '沈家门渔港'],
    },
    {
        'name': '东海秘境探岛游',
        'description': '前往中国最东端的东极岛看日出，感受原生态海岛风光与渔村慢生活。',
        'route_type': '探险游',
        'spot_names': ['沈家门渔港', '东极岛'],
    },
    {
        'name': '嵊泗碧海度假游',
        'description': '漫步嵊泗列岛，追寻花鸟岛荧光海，享受远离喧嚣的海岛慢时光。',
        'route_type': '度假游',
        'spot_names': ['嵊泗列岛', '花鸟岛'],
    },
    {
        'name': '武侠海岛浪漫游',
        'description': '探访金庸笔下桃花岛，漫步定海古城百年老街，品味舟山人文底蕴。',
        'route_type': '文化游',
        'spot_names': ['桃花岛', '定海古城'],
    },
    {
        'name': '海岛全景环游',
        'description': '一次打卡舟山多座经典岛屿，从朱家尖到岱山再到秀山，尽览海岛风情。',
        'route_type': '环岛游',
        'spot_names': ['朱家尖', '岱山岛', '秀山岛'],
    },
    {
        'name': '渔港海鲜美食游',
        'description': '逛沈家门夜排档，游定海古城，品尝最正宗的舟山海鲜盛宴。',
        'route_type': '美食游',
        'spot_names': ['沈家门渔港', '定海古城', '朱家尖'],
    },
]

foods_data = [
    {
        'name': '舟山带鱼',
        'description': '舟山渔场特产，肉质鲜嫩，清蒸红烧皆宜，被誉为"东海带鱼甲天下"。',
        'longitude': 122.2975,
        'latitude': 29.9539,
        'spot_name': '沈家门渔港',
        'category': '海鲜',
        'price_range': '40-80元',
    },
    {
        'name': '红膏呛蟹',
        'description': '舟山传统名菜，选用膏满肉肥的梭子蟹腌制，蟹膏鲜红饱满，入口即化。',
        'longitude': 122.2980,
        'latitude': 29.9545,
        'spot_name': '沈家门渔港',
        'category': '海鲜',
        'price_range': '60-120元',
    },
    {
        'name': '舟山海鲜面',
        'description': '以新鲜海鲜为浇头的汤面，虾蟹贝类齐全，汤鲜味美，舟山人的早餐首选。',
        'longitude': 122.1070,
        'latitude': 30.0190,
        'spot_name': '定海古城',
        'category': '面食',
        'price_range': '15-35元',
    },
    {
        'name': '葱油梭子蟹',
        'description': '舟山家常名菜，鲜活梭子蟹清蒸后淋上滚烫葱油，鲜香四溢。',
        'longitude': 122.3910,
        'latitude': 29.8920,
        'spot_name': '朱家尖',
        'category': '海鲜',
        'price_range': '50-100元',
    },
    {
        'name': '普陀素斋',
        'description': '普陀山寺院传统素食，以豆制品和山珍为原料，做工精细，清淡可口。',
        'longitude': 122.3850,
        'latitude': 29.9855,
        'spot_name': '普陀山',
        'category': '素食',
        'price_range': '20-50元',
    },
    {
        'name': '嵊泗贻贝',
        'description': '嵊泗特产淡菜，个大肉厚，鲜甜爽口，是当地最具代表性的海鲜食材。',
        'longitude': 122.4515,
        'latitude': 30.7270,
        'spot_name': '嵊泗列岛',
        'category': '海鲜',
        'price_range': '30-60元',
    },
    {
        'name': '舟山鱼丸',
        'description': '手工鱼肉丸子，Q弹爽滑，汤汁鲜美，是舟山街头巷尾常见的传统小吃。',
        'longitude': 122.1065,
        'latitude': 30.0185,
        'spot_name': '定海古城',
        'category': '小吃',
        'price_range': '10-20元',
    },
    {
        'name': '倭井潭硬糕',
        'description': '岱山传统糕点，口感酥硬，甜而不腻，是舟山著名的非遗特色小吃。',
        'longitude': 122.2045,
        'latitude': 30.2440,
        'spot_name': '岱山岛',
        'category': '糕点',
        'price_range': '10-25元',
    },
    {
        'name': '东极岛海螺',
        'description': '东极岛海域野生海螺，个大肉肥，白灼蘸酱油醋最能体现原汁原味。',
        'longitude': 122.7030,
        'latitude': 30.0980,
        'spot_name': '东极岛',
        'category': '海鲜',
        'price_range': '30-60元',
    },
    {
        'name': '桃花岛对虾',
        'description': '桃花岛近海养殖对虾，肉质紧实弹牙，盐水白灼最为鲜美。',
        'longitude': 122.2170,
        'latitude': 29.8505,
        'spot_name': '桃花岛',
        'category': '海鲜',
        'price_range': '40-80元',
    },
    {
        'name': '呛虾',
        'description': '活虾用黄酒浸泡入味，生食鲜甜弹嫩，是舟山最具特色的生腌美食。',
        'longitude': 122.2978,
        'latitude': 29.9542,
        'spot_name': '沈家门渔港',
        'category': '海鲜',
        'price_range': '50-90元',
    },
    {
        'name': '秀山泥螺',
        'description': '秀山岛滩涂特产，腌制后口感脆嫩，咸鲜适口，是佐粥下饭的佳品。',
        'longitude': 122.1835,
        'latitude': 30.1505,
        'spot_name': '秀山岛',
        'category': '海鲜',
        'price_range': '15-30元',
    },
]

with app.app_context():
    if Spot.query.count() == 0:
        spot_map = {}
        for data in spots_data:
            spot = Spot(**data)
            db.session.add(spot)
            db.session.flush()
            spot_map[spot.name] = spot.id
        db.session.commit()
        print(f'已插入 {len(spots_data)} 个景点')
    else:
        spot_map = {s.name: s.id for s in Spot.query.all()}
        print('景点数据已存在，跳过')

    if TourRoute.query.count() == 0:
        for data in routes_data:
            spot_names = data.pop('spot_names')
            spot_ids = [spot_map[n] for n in spot_names if n in spot_map]
            data['spots'] = spot_ids
            route = TourRoute(**data)
            db.session.add(route)
        db.session.commit()
        print(f'已插入 {len(routes_data)} 条路线')
    else:
        print('路线数据已存在，跳过')

    if Food.query.count() == 0:
        for data in foods_data:
            spot_name = data.pop('spot_name')
            data['spot_id'] = spot_map.get(spot_name)
            food = Food(**data)
            db.session.add(food)
        db.session.commit()
        print(f'已插入 {len(foods_data)} 个美食')
    else:
        print('美食数据已存在，跳过')
