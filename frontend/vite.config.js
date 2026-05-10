// vite.config.js
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 3000, // 前端开发服务器端口（保持与当前一致）
    host: '0.0.0.0', // 允许外部访问  
    proxy: {
      // 配置代理规则：将以 /api 开头的请求转发到后端
      '/api': {
        // target: 'http://209.38.57.222:44333', // 后端接口地址
        target: 'http://127.0.0.1:44333', // 后端接口地址
        changeOrigin: true, // 允许跨域
        rewrite: (path) => path.replace(/^\/api/, '') // 去掉请求路径中的 /api 前缀
      }
    }
  }
})
