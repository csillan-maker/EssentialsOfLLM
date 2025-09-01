import React, { useState } from "react";
import {
  Container,
  Typography,
  TextField,
  Button,
  Box,
  CircularProgress,
  Paper,
} from "@mui/material";

function App() {
  const [query, setQuery] = useState("");
  const [maxN, setMaxN] = useState(2);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setResult("");
    try {
      const response = await fetch("http://localhost:8000/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_query: query, max_n: maxN }),
      });
      if (!response.ok) throw new Error("Server error");
      const data = await response.json();
      setResult(data.recommendation);
    } catch (err) {
      setError("Failed to get recommendation.");
    }
    setLoading(false);
  };

  return (
    <Container maxWidth="sm" sx={{ mt: 8 }}>
      <Paper elevation={3} sx={{ p: 4 }}>
        <Typography variant="h4" align="center" gutterBottom>
          📚 Book Recommendation Chatbot
        </Typography>
        <Box component="form" onSubmit={handleSubmit} sx={{ mb: 2 }}>
          <TextField
            label="Your question"
            variant="outlined"
            fullWidth
            required
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            sx={{ mb: 2 }}
          />
          <TextField
            label="Number of recommendations"
            type="number"
            variant="outlined"
            fullWidth
            value={maxN}
            onChange={(e) => setMaxN(Number(e.target.value))}
            inputProps={{ min: 1, max: 5 }}
            sx={{ mb: 2 }}
          />
          <Button
            type="submit"
            variant="contained"
            color="primary"
            fullWidth
            disabled={loading}
          >
            {loading ? <CircularProgress size={24} /> : "Ask"}
          </Button>
        </Box>
        {error && (
          <Typography color="error" align="center" sx={{ mb: 2 }}>
            {error}
          </Typography>
        )}
        {result && (
          <Paper elevation={1} sx={{ p: 2, mt: 2, background: "#f5f5f5" }}>
            <Typography variant="h6">Recommendation:</Typography>
            <Typography>{result}</Typography>
          </Paper>
        )}
      </Paper>
    </Container>
  );
}

export default App;