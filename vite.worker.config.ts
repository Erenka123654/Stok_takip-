import { defineConfig } from 'vite';
export default defineConfig({
  build: {
    outDir: 'dist-worker',
    emptyOutDir: true,
    target: 'es2022',
    lib: { entry: 'src/worker/index.ts', formats: ['es'], fileName: () => 'index.js' },
    rollupOptions: { output: { inlineDynamicImports: true } }
  }
});
