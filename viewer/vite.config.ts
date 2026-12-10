import { defineConfig } from "vite";
import { formaPlugin } from "./server/plugin";

export default defineConfig({
  plugins: [formaPlugin()],
  server: { port: 5180, host: "127.0.0.1", watch: { ignored: ["**/node_modules/**", "**/.cache/**", "**/*.tmp.glb"] } },
});
