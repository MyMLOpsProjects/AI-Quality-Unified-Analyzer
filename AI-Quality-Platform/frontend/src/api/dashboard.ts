import api from "./axios";

export interface HealthResponse {
    application?: string;
    message?: string;
    status?: string;
    version?: string;
}

export interface Device {
    id?: number;
    serial_number: string;
    device_name: string;
    manufacturer?: string | null;
    android_version?: string | null;
    sdk?: string | null;
    build_number?: string | null;
    battery?: number | null;
    status?: string;
    created_at?: string;
}

export interface LogEntry {
    id: number;
    timestamp: string;
    pid: string;
    tid: string;
    level: string;
    tag: string;
    message: string;
    created_at: string;
}

export type LogStats = Record<string, number>;

export interface TimelineEvent {
    timestamp: string;
    level: string;
    tag: string;
    event: string;
    confidence?: number;
}

export interface AIAnalysis {
    summary: string;
    severity: string;
    root_cause: string;
    recommendations: string[];
    confidence: number;
}

export interface AIAnalyzeResponse {
    success: boolean;
    message?: string;
    analysis?: AIAnalysis;
}

export type EvidenceBundle = Record<"activity" | "battery" | "cpu" | "memory" | "properties", string>;

export interface InvestigationResponse {
    status: string;
    message?: string;
    analysis?: AIAnalysis;
    reports?: Record<string, string>;
    agents?: Record<string, unknown>;
}

export interface WorkflowResponse {
    success: boolean;
    devices?: Device[];
    logs_collected?: number;
    evidence?: EvidenceBundle;
    investigation?: InvestigationResponse;
}

export async function fetchHealth() {
    const { data } = await api.get<HealthResponse>("/health");
    return data;
}

export async function fetchPing() {
    const { data } = await api.get<HealthResponse>("/ping");
    return data;
}

export async function fetchDevices() {
    const { data } = await api.get<Device[]>("/devices");
    return data;
}

export async function discoverAndroidDevices() {
    const { data } = await api.get<Device[]>("/android/devices");
    return data;
}

export async function fetchLogs(limit = 150) {
    const { data } = await api.get<LogEntry[]>("/logs", {
        params: { limit }
    });
    return data;
}

export async function fetchLogStats() {
    const { data } = await api.get<LogStats>("/logs/stats");
    return data;
}

export async function fetchTimeline() {
    const { data } = await api.get<TimelineEvent[]>("/timeline");
    return data;
}

export async function collectLogs() {
    const { data } = await api.post<{ logs_saved: number }>("/logs/collect");
    return data;
}

export async function collectEvidence() {
    const { data } = await api.post<EvidenceBundle>("/evidence/collect");
    return data;
}

export async function runAIAnalysis() {
    const { data } = await api.post<AIAnalyzeResponse>("/ai/analyze");
    return data;
}

export async function runInvestigation() {
    const { data } = await api.post<InvestigationResponse>("/investigation/run");
    return data;
}

export async function runWorkflow() {
    const { data } = await api.post<WorkflowResponse>("/workflow/run");
    return data;
}
