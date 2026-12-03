
const express = require("express");
const { createProxyMiddleware } = require("http-proxy-middleware");

const app = express();

app.get("/health", (req, res) => {
    res.json({
        status: "healthy",
        service: "api-gateway"
    });
});

app.use(
    "/api/users",
    createProxyMiddleware({
        target: "http://user-service:8001",
        changeOrigin: true,
        pathRewrite: {
            "^/api/users": "/users"
        }
    })
);

app.use(
    "/api/products",
    createProxyMiddleware({
        target: "http://product-service:8002",
        changeOrigin: true,
        pathRewrite: {
            "^/api/products": "/products"
        }
    })
);

const PORT = 3000;

app.listen(PORT, "0.0.0.0", () => {
    console.log(`API Gateway running on port ${PORT}`);
});
