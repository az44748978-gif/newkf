
# AI Customer Agent Full Stack Demo

## 启动后端
1. 安装依赖
```
cd backend
pip install -r requirements.txt
```
2. 配置 .env 文件，填入 OpenAI Key 和飞书 Webhook
3. 启动服务
```
uvicorn main:app --reload
```

## 启动前端
1. 安装依赖
```
cd frontend
npm install
npm start
```
2. 打开浏览器访问 http://localhost:3000
