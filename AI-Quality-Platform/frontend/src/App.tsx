import { useCallback, useEffect, useMemo, useState } from "react";
import type { Dispatch, ReactNode, SetStateAction } from "react";
import { isAxiosError } from "axios";
import {
    Alert,
    Button,
    Chip,
    CircularProgress,
    Divider,
    IconButton,
    LinearProgress,
    Paper,
    Stack,
    Tab,
    Table,
    TableBody,
    TableCell,
    TableHead,
    TableRow,
    Tabs,
    Tooltip,
    Typography
} from "@mui/material";
import AutoAwesomeRoundedIcon from "@mui/icons-material/AutoAwesomeRounded";
import BugReportRoundedIcon from "@mui/icons-material/BugReportRounded";
import CheckCircleRoundedIcon from "@mui/icons-material/CheckCircleRounded";
import DeviceHubRoundedIcon from "@mui/icons-material/DeviceHubRounded";
import ErrorOutlineRoundedIcon from "@mui/icons-material/ErrorOutlineRounded";
import FactCheckRoundedIcon from "@mui/icons-material/FactCheckRounded";
import InsightsRoundedIcon from "@mui/icons-material/InsightsRounded";
import MemoryRoundedIcon from "@mui/icons-material/MemoryRounded";
import PlayArrowRoundedIcon from "@mui/icons-material/PlayArrowRounded";
import RefreshRoundedIcon from "@mui/icons-material/RefreshRounded";
import ReportProblemRoundedIcon from "@mui/icons-material/ReportProblemRounded";
import ScienceRoundedIcon from "@mui/icons-material/ScienceRounded";
import StorageRoundedIcon from "@mui/icons-material/StorageRounded";
import TimelineRoundedIcon from "@mui/icons-material/TimelineRounded";
import WarningAmberRoundedIcon from "@mui/icons-material/WarningAmberRounded";
import {
    Bar,
    BarChart,
    CartesianGrid,
    Cell,
    Pie,
    PieChart,
    ResponsiveContainer,
    Tooltip as ChartTooltip,
    XAxis,
    YAxis
} from "recharts";
import "./App.css";
import heroMark from "./assets/hero.png";
import {
    collectEvidence,
    collectLogs,
    discoverAndroidDevices,
    fetchDevices,
    fetchHealth,
    fetchLogs,
    fetchLogStats,
    fetchPing,
    fetchTimeline,
    runAIAnalysis,
    runInvestigation,
    runWorkflow
} from "./api/dashboard";
import type {
    AIAnalysis,
    Device,
    EvidenceBundle,
    HealthResponse,
    LogEntry,
    LogStats,
    TimelineEvent
} from "./api/dashboard";

type ActionId = "discover" | "collect-logs" | "collect-evidence" | "ai" | "investigation" | "workflow";
type ActionStatus = "success" | "error";
type LogFilter = "ALL" | "E" | "W" | "I";
type UnknownRecord = Record<string, unknown>;

interface ActionDefinition {
    id: ActionId;
    label: string;
    endpoint: string;
    icon: ReactNode;
    run: () => Promise<unknown>;
}

interface ActionResult {
    id: ActionId;
    label: string;
    endpoint: string;
    payload: unknown;
    receivedAt: string;
    status: ActionStatus;
}

interface LevelChartPoint {
    key: string;
    label: string;
    count: number;
    color: string;
}

interface QueryState<T> {
    data?: T;
    error?: unknown;
    isLoading: boolean;
    isSuccess: boolean;
}

const LEVEL_META: Record<string, { color: string; label: string }> = {
    E: { color: "#b42318", label: "Errors" },
    W: { color: "#d97706", label: "Warnings" },
    I: { color: "#087f8c", label: "Info" },
    D: { color: "#5b5f97", label: "Debug" },
    V: { color: "#5d6677", label: "Verbose" },
    F: { color: "#7f1d1d", label: "Fatal" }
};

const LOG_FILTERS: LogFilter[] = ["ALL", "E", "W", "I"];
const EMPTY_CHART: LevelChartPoint[] = [
    { key: "E", label: "Errors", count: 0, color: LEVEL_META.E.color },
    { key: "W", label: "Warnings", count: 0, color: LEVEL_META.W.color },
    { key: "I", label: "Info", count: 0, color: LEVEL_META.I.color },
    { key: "D", label: "Debug", count: 0, color: LEVEL_META.D.color }
];

function isRecord(value: unknown): value is UnknownRecord {
    return typeof value === "object" && value !== null && !Array.isArray(value);
}

function getErrorMessage(error: unknown) {
    if (isAxiosError(error)) {
        const data = error.response?.data;

        if (isRecord(data)) {
            const detail = data.detail;
            const message = data.message;

            if (typeof detail === "string") {
                return detail;
            }

            if (typeof message === "string") {
                return message;
            }
        }

        if (typeof data === "string") {
            return data;
        }

        return error.message;
    }

    if (error instanceof Error) {
        return error.message;
    }

    return "Unexpected error";
}

function formatTimestamp(value?: string) {
    if (!value) {
        return "-";
    }

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return value;
    }

    return date.toLocaleString([], {
        day: "2-digit",
        hour: "2-digit",
        minute: "2-digit",
        month: "short"
    });
}

function levelMeta(level?: string) {
    if (!level) {
        return { color: "#5d6677", label: "Unknown" };
    }

    return LEVEL_META[level] ?? { color: "#5d6677", label: level };
}

function buildLevelChart(stats?: LogStats, logs?: LogEntry[]) {
    const source = new Map<string, number>();

    if (stats && Object.keys(stats).length > 0) {
        Object.entries(stats).forEach(([level, count]) => {
            source.set(level, Number(count) || 0);
        });
    } else {
        logs?.forEach((log) => {
            source.set(log.level, (source.get(log.level) ?? 0) + 1);
        });
    }

    if (source.size === 0) {
        return EMPTY_CHART;
    }

    const known = Object.keys(LEVEL_META).map((level) => ({
        key: level,
        label: LEVEL_META[level].label,
        count: source.get(level) ?? 0,
        color: LEVEL_META[level].color
    }));

    const extra = Array.from(source.entries())
        .filter(([level]) => !(level in LEVEL_META))
        .map(([level, count]) => ({
            key: level,
            label: level,
            count,
            color: "#5d6677"
        }));

    return [...known, ...extra].filter((item) => item.count > 0 || ["E", "W", "I", "D"].includes(item.key));
}

function emptyQuery<T>(): QueryState<T> {
    return {
        isLoading: true,
        isSuccess: false
    };
}

async function resolveQuery<T>(
    setter: Dispatch<SetStateAction<QueryState<T>>>,
    queryFn: () => Promise<T>
) {
    setter((current) => ({
        ...current,
        error: undefined,
        isLoading: true
    }));

    try {
        const data = await queryFn();

        setter({
            data,
            isLoading: false,
            isSuccess: true
        });
    } catch (error) {
        setter((current) => ({
            ...current,
            error,
            isLoading: false,
            isSuccess: false
        }));
    }
}

function useDashboardQueries() {
    const [healthQuery, setHealthQuery] = useState<QueryState<HealthResponse>>(emptyQuery);
    const [pingQuery, setPingQuery] = useState<QueryState<HealthResponse>>(emptyQuery);
    const [devicesQuery, setDevicesQuery] = useState<QueryState<Device[]>>(emptyQuery);
    const [logsQuery, setLogsQuery] = useState<QueryState<LogEntry[]>>(emptyQuery);
    const [statsQuery, setStatsQuery] = useState<QueryState<LogStats>>(emptyQuery);
    const [timelineQuery, setTimelineQuery] = useState<QueryState<TimelineEvent[]>>(emptyQuery);

    const refresh = useCallback(async () => {
        await Promise.allSettled([
            resolveQuery(setHealthQuery, fetchHealth),
            resolveQuery(setPingQuery, fetchPing),
            resolveQuery(setDevicesQuery, fetchDevices),
            resolveQuery(setLogsQuery, () => fetchLogs(150)),
            resolveQuery(setStatsQuery, fetchLogStats),
            resolveQuery(setTimelineQuery, fetchTimeline)
        ]);
    }, []);

    useEffect(() => {
        void refresh();

        const timer = window.setInterval(() => {
            void refresh();
        }, 30000);

        return () => window.clearInterval(timer);
    }, [refresh]);

    return {
        devicesQuery,
        healthQuery,
        logsQuery,
        pingQuery,
        refresh,
        statsQuery,
        timelineQuery
    };
}

function formatPayload(payload: unknown) {
    const formatted = JSON.stringify(payload, null, 2);

    if (!formatted) {
        return "No payload";
    }

    return formatted.length > 1200 ? `${formatted.slice(0, 1200)}...` : formatted;
}

function isAIAnalysis(value: unknown): value is AIAnalysis {
    return (
        isRecord(value) &&
        typeof value.summary === "string" &&
        typeof value.severity === "string" &&
        typeof value.root_cause === "string" &&
        Array.isArray(value.recommendations) &&
        typeof value.confidence === "number"
    );
}

function extractAnalysis(payload: unknown): AIAnalysis | undefined {
    if (!isRecord(payload)) {
        return undefined;
    }

    if (isAIAnalysis(payload.analysis)) {
        return payload.analysis;
    }

    if (isRecord(payload.investigation) && isAIAnalysis(payload.investigation.analysis)) {
        return payload.investigation.analysis;
    }

    return undefined;
}

function isEvidenceBundle(value: unknown): value is EvidenceBundle {
    return (
        isRecord(value) &&
        ["activity", "battery", "cpu", "memory", "properties"].every((key) => typeof value[key] === "string")
    );
}

function extractEvidence(payload: unknown): EvidenceBundle | undefined {
    if (isEvidenceBundle(payload)) {
        return payload;
    }

    if (isRecord(payload) && isEvidenceBundle(payload.evidence)) {
        return payload.evidence;
    }

    return undefined;
}

function MetricCard({
    helper,
    icon,
    label,
    loading,
    tone,
    value
}: {
    helper: string;
    icon: ReactNode;
    label: string;
    loading?: boolean;
    tone: "danger" | "info" | "success" | "warning";
    value: ReactNode;
}) {
    return (
        <Paper className={`metric-card metric-card--${tone}`} elevation={0}>
            <div className="metric-card__icon">{icon}</div>
            <div className="metric-card__body">
                <span className="metric-card__label">{label}</span>
                <strong className="metric-card__value">{loading ? "..." : value}</strong>
                <span className="metric-card__helper">{helper}</span>
            </div>
        </Paper>
    );
}

function PanelHeader({ icon, kicker, title }: { icon: ReactNode; kicker?: string; title: string }) {
    return (
        <div className="panel-header">
            <div className="panel-header__icon">{icon}</div>
            <div>
                {kicker ? <span className="panel-kicker">{kicker}</span> : null}
                <Typography component="h2" variant="h6">
                    {title}
                </Typography>
            </div>
        </div>
    );
}

function EmptyState({ children }: { children: ReactNode }) {
    return <div className="empty-state">{children}</div>;
}

function LevelChip({ level }: { level?: string }) {
    const meta = levelMeta(level);

    return (
        <Chip
            label={level ?? "?"}
            size="small"
            sx={{
                bgcolor: `${meta.color}18`,
                borderColor: `${meta.color}55`,
                color: meta.color,
                fontWeight: 800
            }}
            variant="outlined"
        />
    );
}

function App() {
    const [actionLog, setActionLog] = useState<ActionResult[]>([]);
    const [actionPending, setActionPending] = useState<ActionId | null>(null);
    const [logFilter, setLogFilter] = useState<LogFilter>("ALL");
    const {
        devicesQuery,
        healthQuery,
        logsQuery,
        pingQuery,
        refresh,
        statsQuery,
        timelineQuery
    } = useDashboardQueries();

    const actions = useMemo<ActionDefinition[]>(
        () => [
            {
                endpoint: "GET /android/devices",
                icon: <DeviceHubRoundedIcon />,
                id: "discover",
                label: "Discover Devices",
                run: discoverAndroidDevices
            },
            {
                endpoint: "POST /logs/collect",
                icon: <StorageRoundedIcon />,
                id: "collect-logs",
                label: "Collect Logs",
                run: collectLogs
            },
            {
                endpoint: "POST /evidence/collect",
                icon: <ScienceRoundedIcon />,
                id: "collect-evidence",
                label: "Collect Evidence",
                run: collectEvidence
            },
            {
                endpoint: "POST /ai/analyze",
                icon: <AutoAwesomeRoundedIcon />,
                id: "ai",
                label: "Run AI Analysis",
                run: runAIAnalysis
            },
            {
                endpoint: "POST /investigation/run",
                icon: <FactCheckRoundedIcon />,
                id: "investigation",
                label: "Run Investigation",
                run: runInvestigation
            },
            {
                endpoint: "POST /workflow/run",
                icon: <PlayArrowRoundedIcon />,
                id: "workflow",
                label: "Run Workflow",
                run: runWorkflow
            }
        ],
        []
    );

    const runAction = useCallback(
        async (action: ActionDefinition) => {
            setActionPending(action.id);

            try {
                const payload = await action.run();

                const result: ActionResult = {
                    endpoint: action.endpoint,
                    id: action.id,
                    label: action.label,
                    payload,
                    receivedAt: new Date().toISOString(),
                    status: "success"
                };

                setActionLog((current) => [result, ...current].slice(0, 8));
                await refresh();
            } catch (error) {
                const result: ActionResult = {
                    endpoint: action.endpoint,
                    id: action.id,
                    label: action.label,
                    payload: { message: getErrorMessage(error) },
                    receivedAt: new Date().toISOString(),
                    status: "error"
                };

                setActionLog((current) => [result, ...current].slice(0, 8));
            } finally {
                setActionPending(null);
            }
        },
        [refresh]
    );

    const chartData = useMemo(
        () => buildLevelChart(statsQuery.data, logsQuery.data),
        [logsQuery.data, statsQuery.data]
    );

    const devices = devicesQuery.data ?? [];
    const logs = logsQuery.data ?? [];
    const timeline = timelineQuery.data ?? [];
    const totalLogs = chartData.reduce((total, item) => total + item.count, 0);
    const errorCount = chartData.find((item) => item.key === "E")?.count ?? 0;
    const warningCount = chartData.find((item) => item.key === "W")?.count ?? 0;
    const apiOnline = healthQuery.isSuccess && healthQuery.data?.status === "healthy";
    const apiMessage = pingQuery.data?.message ?? healthQuery.data?.status ?? "No response";
    const latestAction = actionLog[0];
    const latestAnalysis = useMemo(() => {
        for (const result of actionLog) {
            const analysis = extractAnalysis(result.payload);

            if (analysis) {
                return analysis;
            }
        }

        return undefined;
    }, [actionLog]);
    const latestEvidence = useMemo(() => {
        for (const result of actionLog) {
            const evidence = extractEvidence(result.payload);

            if (evidence) {
                return evidence;
            }
        }

        return undefined;
    }, [actionLog]);
    const filteredLogs = useMemo(() => {
        if (logFilter === "ALL") {
            return logs;
        }

        return logs.filter((log) => log.level === logFilter);
    }, [logFilter, logs]);
    const loadingAny = healthQuery.isLoading || logsQuery.isLoading || devicesQuery.isLoading || statsQuery.isLoading;
    const firstError = healthQuery.error ?? devicesQuery.error ?? logsQuery.error ?? statsQuery.error ?? timelineQuery.error;
    const confidence = Math.round((latestAnalysis?.confidence ?? 0) * 100);
    const confidenceData = [
        { name: "Confidence", value: confidence },
        { name: "Open", value: Math.max(0, 100 - confidence) }
    ];

    return (
        <div className="app-shell">
            {loadingAny ? <LinearProgress className="top-progress" /> : null}

            <header className="dashboard-header">
                <div className="brand-block">
                    <img alt="" className="brand-mark" src={heroMark} />
                    <div>
                        <span className="eyebrow">AQUA</span>
                        <Typography component="h1" variant="h3">
                            AI Quality Platform
                        </Typography>
                        <p className="header-copy">Android evidence, log intelligence, and AI investigations from the FastAPI backend.</p>
                    </div>
                </div>

                <Stack className="header-actions" direction="row" spacing={1}>
                    <Chip
                        color={apiOnline ? "success" : "error"}
                        icon={apiOnline ? <CheckCircleRoundedIcon /> : <ReportProblemRoundedIcon />}
                        label={apiOnline ? "API healthy" : "API offline"}
                        variant="outlined"
                    />
                    <Tooltip title="Refresh dashboard data">
                        <IconButton
                            aria-label="Refresh dashboard data"
                            color="primary"
                            onClick={() => {
                                void refresh();
                            }}
                        >
                            <RefreshRoundedIcon />
                        </IconButton>
                    </Tooltip>
                </Stack>
            </header>

            <main className="dashboard-main">
                {firstError ? <Alert severity="warning">{getErrorMessage(firstError)}</Alert> : null}

                <section className="metric-grid" aria-label="Platform overview">
                    <MetricCard
                        helper={apiMessage}
                        icon={<CheckCircleRoundedIcon />}
                        label="Backend"
                        loading={healthQuery.isLoading || pingQuery.isLoading}
                        tone={apiOnline ? "success" : "danger"}
                        value={apiOnline ? "Healthy" : "Check"}
                    />
                    <MetricCard
                        helper="Registered devices"
                        icon={<DeviceHubRoundedIcon />}
                        label="Devices"
                        loading={devicesQuery.isLoading}
                        tone="info"
                        value={devices.length}
                    />
                    <MetricCard
                        helper="Latest sample"
                        icon={<BugReportRoundedIcon />}
                        label="Errors"
                        loading={statsQuery.isLoading}
                        tone="danger"
                        value={errorCount}
                    />
                    <MetricCard
                        helper="Latest sample"
                        icon={<WarningAmberRoundedIcon />}
                        label="Warnings"
                        loading={statsQuery.isLoading}
                        tone="warning"
                        value={warningCount}
                    />
                    <MetricCard
                        helper="Indexed entries"
                        icon={<StorageRoundedIcon />}
                        label="Logs"
                        loading={logsQuery.isLoading}
                        tone="success"
                        value={totalLogs}
                    />
                </section>

                <Paper className="command-panel" elevation={0}>
                    <PanelHeader icon={<PlayArrowRoundedIcon />} kicker="Control plane" title="Backend Actions" />
                    <div className="command-actions">
                        {actions.map((action) => {
                            const isRunning = actionPending === action.id;

                            return (
                                <Button
                                    className="action-button"
                                    disabled={actionPending !== null}
                                    key={action.id}
                                    onClick={() => {
                                        void runAction(action);
                                    }}
                                    startIcon={isRunning ? <CircularProgress color="inherit" size={18} /> : action.icon}
                                    variant={action.id === "workflow" ? "contained" : "outlined"}
                                >
                                    {action.label}
                                </Button>
                            );
                        })}
                    </div>
                </Paper>

                <section className="dashboard-grid">
                    <Paper className="dashboard-panel dashboard-panel--wide" elevation={0}>
                        <PanelHeader icon={<InsightsRoundedIcon />} kicker="Log levels" title="Signal Distribution" />
                        <div className="chart-wrap">
                            <ResponsiveContainer height={260} width="100%">
                                <BarChart data={chartData} margin={{ bottom: 8, left: 0, right: 8, top: 12 }}>
                                    <CartesianGrid stroke="#e2e7e8" strokeDasharray="4 4" vertical={false} />
                                    <XAxis dataKey="label" tick={{ fill: "#5d6677", fontSize: 12 }} />
                                    <YAxis allowDecimals={false} tick={{ fill: "#5d6677", fontSize: 12 }} />
                                    <ChartTooltip
                                        contentStyle={{
                                            border: "1px solid #dfe5e8",
                                            borderRadius: 8,
                                            boxShadow: "0 12px 30px rgba(17, 24, 39, 0.12)"
                                        }}
                                    />
                                    <Bar dataKey="count" radius={[6, 6, 0, 0]}>
                                        {chartData.map((entry) => (
                                            <Cell fill={entry.color} key={entry.key} />
                                        ))}
                                    </Bar>
                                </BarChart>
                            </ResponsiveContainer>
                        </div>
                    </Paper>

                    <Paper className="dashboard-panel" elevation={0}>
                        <PanelHeader icon={<AutoAwesomeRoundedIcon />} kicker="AI result" title="Assessment" />
                        {latestAnalysis ? (
                            <div className="analysis-grid">
                                <div className="confidence-ring">
                                    <ResponsiveContainer height={142} width="100%">
                                        <PieChart>
                                            <Pie
                                                cx="50%"
                                                cy="50%"
                                                data={confidenceData}
                                                dataKey="value"
                                                endAngle={-270}
                                                innerRadius={44}
                                                outerRadius={62}
                                                startAngle={90}
                                            >
                                                <Cell fill="#087f8c" />
                                                <Cell fill="#e4e9ea" />
                                            </Pie>
                                        </PieChart>
                                    </ResponsiveContainer>
                                    <strong>{confidence}%</strong>
                                    <span>confidence</span>
                                </div>
                                <div>
                                    <Chip className="severity-chip" label={latestAnalysis.severity} />
                                    <p className="analysis-summary">{latestAnalysis.summary}</p>
                                    <Divider />
                                    <span className="detail-label">Root cause</span>
                                    <p>{latestAnalysis.root_cause}</p>
                                </div>
                                <div className="analysis-recommendations">
                                    <span className="detail-label">Recommendations</span>
                                    <ul>
                                        {latestAnalysis.recommendations.slice(0, 4).map((recommendation) => (
                                            <li key={recommendation}>{recommendation}</li>
                                        ))}
                                    </ul>
                                </div>
                            </div>
                        ) : (
                            <EmptyState>No AI assessment returned yet.</EmptyState>
                        )}
                    </Paper>

                    <Paper className="dashboard-panel" elevation={0}>
                        <PanelHeader icon={<DeviceHubRoundedIcon />} kicker="Inventory" title="Devices" />
                        {devices.length > 0 ? (
                            <div className="table-scroll">
                                <Table size="small" stickyHeader>
                                    <TableHead>
                                        <TableRow>
                                            <TableCell>Status</TableCell>
                                            <TableCell>Device</TableCell>
                                            <TableCell>Android</TableCell>
                                            <TableCell align="right">Battery</TableCell>
                                        </TableRow>
                                    </TableHead>
                                    <TableBody>
                                        {devices.map((device) => (
                                            <TableRow key={device.id ?? device.serial_number}>
                                                <TableCell>
                                                    <Chip color="success" label={device.status ?? "Connected"} size="small" variant="outlined" />
                                                </TableCell>
                                                <TableCell>
                                                    <strong>{device.device_name}</strong>
                                                    <span className="table-subtext">{device.serial_number}</span>
                                                </TableCell>
                                                <TableCell>{device.android_version ?? "-"}</TableCell>
                                                <TableCell align="right">{device.battery ?? "-"}%</TableCell>
                                            </TableRow>
                                        ))}
                                    </TableBody>
                                </Table>
                            </div>
                        ) : (
                            <EmptyState>No registered devices.</EmptyState>
                        )}
                    </Paper>

                    <Paper className="dashboard-panel" elevation={0}>
                        <PanelHeader icon={<TimelineRoundedIcon />} kicker="Sequence" title="Timeline" />
                        {timeline.length > 0 ? (
                            <div className="timeline-list">
                                {timeline.slice(0, 9).map((event: TimelineEvent, index) => {
                                    const meta = levelMeta(event.level);

                                    return (
                                        <div className="timeline-item" key={`${event.timestamp}-${event.tag}-${index}`}>
                                            <span className="timeline-dot" style={{ backgroundColor: meta.color }} />
                                            <div>
                                                <strong>{event.event}</strong>
                                                <span>
                                                    {formatTimestamp(event.timestamp)} / {event.tag} / {Math.round((event.confidence ?? 0) * 100)}%
                                                </span>
                                            </div>
                                        </div>
                                    );
                                })}
                            </div>
                        ) : (
                            <EmptyState>No timeline events.</EmptyState>
                        )}
                    </Paper>

                    <Paper className="dashboard-panel dashboard-panel--wide" elevation={0}>
                        <PanelHeader icon={<StorageRoundedIcon />} kicker="Logcat" title="Recent Logs" />
                        <Tabs
                            className="log-tabs"
                            onChange={(_event, value: LogFilter) => setLogFilter(value)}
                            value={logFilter}
                            variant="scrollable"
                        >
                            {LOG_FILTERS.map((filter) => (
                                <Tab key={filter} label={filter === "ALL" ? "All" : levelMeta(filter).label} value={filter} />
                            ))}
                        </Tabs>
                        <div className="table-scroll table-scroll--logs">
                            <Table size="small" stickyHeader>
                                <TableHead>
                                    <TableRow>
                                        <TableCell>Level</TableCell>
                                        <TableCell>Time</TableCell>
                                        <TableCell>Tag</TableCell>
                                        <TableCell>Message</TableCell>
                                    </TableRow>
                                </TableHead>
                                <TableBody>
                                    {filteredLogs.slice(0, 80).map((log) => (
                                        <TableRow key={log.id}>
                                            <TableCell>
                                                <LevelChip level={log.level} />
                                            </TableCell>
                                            <TableCell>{formatTimestamp(log.timestamp)}</TableCell>
                                            <TableCell>{log.tag}</TableCell>
                                            <TableCell className="log-message">{log.message}</TableCell>
                                        </TableRow>
                                    ))}
                                    {filteredLogs.length === 0 ? (
                                        <TableRow>
                                            <TableCell colSpan={4}>
                                                <EmptyState>No matching logs.</EmptyState>
                                            </TableCell>
                                        </TableRow>
                                    ) : null}
                                </TableBody>
                            </Table>
                        </div>
                    </Paper>

                    <Paper className="dashboard-panel" elevation={0}>
                        <PanelHeader icon={<MemoryRoundedIcon />} kicker="Evidence" title="Latest Bundle" />
                        {latestEvidence ? (
                            <div className="evidence-grid">
                                {Object.entries(latestEvidence).map(([key, value]) => (
                                    <div className="evidence-item" key={key}>
                                        <span>{key}</span>
                                        <strong>{value.split("/").pop() ?? value}</strong>
                                    </div>
                                ))}
                            </div>
                        ) : (
                            <EmptyState>No evidence bundle returned yet.</EmptyState>
                        )}
                    </Paper>

                    <Paper className="dashboard-panel" elevation={0}>
                        <PanelHeader icon={<ErrorOutlineRoundedIcon />} kicker="Responses" title="Action Feed" />
                        {latestAction ? (
                            <div className="action-feed">
                                {actionLog.map((result) => (
                                    <div className={`action-feed__item action-feed__item--${result.status}`} key={`${result.id}-${result.receivedAt}`}>
                                        <div className="action-feed__heading">
                                            <strong>{result.label}</strong>
                                            <Chip label={result.status} size="small" />
                                        </div>
                                        <span>{result.endpoint}</span>
                                        <span>{formatTimestamp(result.receivedAt)}</span>
                                    </div>
                                ))}
                                <pre className="payload-preview">{formatPayload(latestAction.payload)}</pre>
                            </div>
                        ) : (
                            <EmptyState>No backend action responses.</EmptyState>
                        )}
                    </Paper>
                </section>
            </main>
        </div>
    );
}

export default App;
