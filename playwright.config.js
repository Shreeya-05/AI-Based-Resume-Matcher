const { defineConfig } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  timeout: 120000,
  expect: {
    timeout: 15000,
  },
  use: {
    baseURL: 'http://127.0.0.1:8501',
    channel: 'chrome',
    headless: true,
    trace: 'on-first-retry',
  },
  webServer: [
    {
      command: 'python -m uvicorn resume_matcher.api:app --host 127.0.0.1 --port 8000',
      url: 'http://127.0.0.1:8000/health',
      reuseExistingServer: true,
      timeout: 120000,
    },
    {
      command: 'python -m streamlit run frontend/app.py --server.headless true --server.port 8501',
      url: 'http://127.0.0.1:8501',
      reuseExistingServer: true,
      timeout: 120000,
    },
  ],
});
