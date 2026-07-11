"use client";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "@/services/api";
import type { MemoryEntry, QueryResponse } from "@/types";

// ─── Query Keys ───────────────────────────────────────────────────────────────
export const QUERY_KEYS = {
  memory: ["memory"] as const,
};

// ─── Upload Hook ──────────────────────────────────────────────────────────────
export function useUpload() {
  return useMutation({
    mutationFn: ({
      file,
      onProgress,
    }: {
      file: File;
      onProgress?: (pct: number) => void;
    }) => api.upload(file, onProgress),
  });
}

// ─── Financial Query Hook ─────────────────────────────────────────────────────
export function useFinancialQuery() {
  return useMutation<QueryResponse, Error, string>({
    mutationFn: (query: string) => api.query(query),
  });
}

// ─── Memory Hook ──────────────────────────────────────────────────────────────
export function useMemory() {
  return useQuery<MemoryEntry[], Error>({
    queryKey: QUERY_KEYS.memory,
    queryFn: api.getMemory,
    staleTime: 60_000,
    retry: 2,
  });
}