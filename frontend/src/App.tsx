import {
  Box,
  Button,
  Chip,
  Container,
  Divider,
  LinearProgress,
  Stack,
  Typography,
} from "@mui/material";

const cleanupSignals = [
  { label: "Review queue", value: "128", tone: "warning" },
  { label: "Duplicates", value: "42", tone: "info" },
  { label: "Recoverable storage", value: "3.8 GB", tone: "success" },
] as const;

const priorities = [
  "Provider-independent account model",
  "Event stream for sync, cleanup, analytics, and plugins",
  "Human-approved cleanup recommendations",
  "Attachment hashing with SHA-256",
];

export function App() {
  return (
    <Box sx={{ minHeight: "100vh", bgcolor: "background.default" }}>
      <Box component="header" sx={{ borderBottom: "1px solid #d8dde6", bgcolor: "#ffffff" }}>
        <Container maxWidth="xl" sx={{ py: 2 }}>
          <Stack direction="row" alignItems="center" justifyContent="space-between">
            <Typography variant="h1">Orion</Typography>
            <Button variant="contained" disableElevation>
              Connect account
            </Button>
          </Stack>
        </Container>
      </Box>

      <Container maxWidth="xl" sx={{ py: 4 }}>
        <Stack spacing={4}>
          <Box>
            <Typography variant="h2" sx={{ mb: 1 }}>
              Mail Operating System
            </Typography>
            <Typography color="text.secondary" sx={{ maxWidth: 760 }}>
              A provider-independent command center for synchronization, cleanup, analytics,
              automation, and AI-assisted email decisions.
            </Typography>
          </Box>

          <Stack direction={{ xs: "column", md: "row" }} spacing={2}>
            {cleanupSignals.map((signal) => (
              <Box
                key={signal.label}
                sx={{
                  flex: 1,
                  border: "1px solid #d8dde6",
                  borderRadius: 2,
                  bgcolor: "#ffffff",
                  p: 2,
                }}
              >
                <Stack direction="row" justifyContent="space-between" alignItems="center">
                  <Typography fontWeight={700}>{signal.label}</Typography>
                  <Chip label={signal.tone} size="small" color={signal.tone} />
                </Stack>
                <Typography sx={{ mt: 2, fontSize: "2rem", fontWeight: 700 }}>
                  {signal.value}
                </Typography>
              </Box>
            ))}
          </Stack>

          <Box sx={{ border: "1px solid #d8dde6", borderRadius: 2, bgcolor: "#ffffff", p: 3 }}>
            <Typography variant="h2">Sprint 0 Readiness</Typography>
            <LinearProgress variant="determinate" value={35} sx={{ my: 2 }} />
            <Divider sx={{ mb: 2 }} />
            <Stack spacing={1}>
              {priorities.map((priority) => (
                <Typography key={priority} color="text.secondary">
                  {priority}
                </Typography>
              ))}
            </Stack>
          </Box>
        </Stack>
      </Container>
    </Box>
  );
}
