const API = process.env.API_URL || "http://127.0.0.1:8000";

export default {
  devIndicators: false,
  agentRules: false,
  experimental: { agentUpgrade: false, proxyTimeout: 300000 },
  async rewrites() {
    return [{ source: "/api/:path*", destination: `${API}/api/:path*` }];
  },
};
