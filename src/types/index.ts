// ─── API Response Types ───────────────────────────────────────────────────────

export interface UploadResponse {
  message: string;
  total_chunks: number;
}

export interface RetrievedDoc {
  page: number;
  text: string;
}

export interface QueryResponse {
  retrieved_docs: RetrievedDoc[];
  memory_context: MemoryEntry[];
  analyst_report: string;
  risk_report: string;
  verification_report: string;
  final_response: string;
}

export interface MemoryEntry {
  company: string;
  summary: string;
  risks: string[];
  recommendation: string;
  timestamp?: string;
}

// ─── Chart Data Types ─────────────────────────────────────────────────────────

export interface RevenueDataPoint {
  year: string;
  revenue: number;
  netIncome?: number;
  growth?: number;
}

export interface RiskDataPoint {
  category: string;
  score: number;
  fill?: string;
}

export interface FinancialMetric {
  label: string;
  value: string;
  change: number;
  trend: "up" | "down" | "flat";
  unit?: string;
}

export interface CompanyProfile {
  name: string;
  ticker: string;
  sector: string;
  marketCap: string;
  revenue: RevenueDataPoint[];
  metrics: FinancialMetric[];
  riskScore: number;
  recommendation: "Buy" | "Hold" | "Sell" | "Positive Outlook" | "Negative Outlook";
}

// ─── UI State Types ───────────────────────────────────────────────────────────

export type LoadingState = "idle" | "loading" | "success" | "error";

export interface AgentPanelData {
  title: string;
  icon: string;
  content: string;
  type: "analyst" | "risk" | "verification";
}