import vue from "@vitejs/plugin-vue";
import AutoImport from "unplugin-auto-import/vite";
import createCompression from "./compression";
export default function createVitePlugins(viteEnv, isBuild = false) {
  const vitePlugins = [vue()];
  vitePlugins.push(
    AutoImport({
      imports: ["vue", "vue-router"],
    })
  );
  isBuild && vitePlugins.push(...createCompression(viteEnv));
  return vitePlugins;
  
}
