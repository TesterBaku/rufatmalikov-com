import { defineConfig } from '@playwright/test';
import dotenv from 'dotenv';

dotenv.config();

export default defineConfig({
  globalSetup: './global-setup', // bazanı bir dəfə sıfırla
  use: {
    baseURL: process.env.BASE_URL,
  },
});
