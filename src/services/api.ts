import axios from "axios";
import type { QueryResponse, UploadResponse, MemoryEntry } from "@/types";

const BASE = process.env.NEXT_PUBLIC_API_URL || "/api";

const client = axios.create({
  baseURL: BASE,
  timeout: 60_000,
  headers: { "Content-Type": "application/json" },
});

// ─── Interceptors ─────────────────────────────────────────────────────────────

client.interceptors.response.use(
  (res) => res,
  (err) => {
    const message =
      err.response?.data?.detail ||
      err.response?.data?.message ||
      err.message ||
      "An unexpected error occurred";
    return Promise.reject(new Error(message));
  }
);

// ─── API Methods ──────────────────────────────────────────────────────────────

export const api = {
  /** Upload a PDF file for processing */
  upload: async (file: File, onProgress?: (pct: number) => void): Promise<UploadResponse> => {
    const form = new FormData();
    form.append("file", file);
    const { data } = await client.post<UploadResponse>("/upload", form, {
      headers: { "Content-Type": "multipart/form-data" },
      onUploadProgress: (e) => {
        if (onProgress && e.total) {
          onProgress(Math.round((e.loaded * 100) / e.total));
        }
      },
    });
    return data;
  },

  /** Run a financial query through the multi-agent pipeline */
  query: async (query: string): Promise<QueryResponse> => {
    const { data } = await client.post<QueryResponse>("/query", { query });
    return data;
  },

  /** Fetch all memory entries */
  getMemory: async (): Promise<MemoryEntry[]> => {
    const { data } = await client.get<MemoryEntry[]>("/memory");
    return data;
  },
};

export default api;