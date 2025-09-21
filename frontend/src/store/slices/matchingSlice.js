import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

// Async thunks
export const runMatching = createAsyncThunk(
  'matching/runMatching',
  async (params = {}, { rejectWithValue }) => {
    try {
      const response = await api.post('/matching/run', params);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to run matching');
    }
  }
);

export const fetchMatchingResults = createAsyncThunk(
  'matching/fetchResults',
  async (filters = {}, { rejectWithValue }) => {
    try {
      const response = await api.get('/matching/results', { params: filters });
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch matching results');
    }
  }
);

export const fetchMatchingStats = createAsyncThunk(
  'matching/fetchStats',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/matching/stats');
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch matching stats');
    }
  }
);

export const getMatchingExplanation = createAsyncThunk(
  'matching/getExplanation',
  async ({ candidateId, internshipId }, { rejectWithValue }) => {
    try {
      const response = await api.get(`/matching/explain/${candidateId}/${internshipId}`);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to get matching explanation');
    }
  }
);

const initialState = {
  results: [],
  stats: null,
  explanation: null,
  loading: false,
  error: null,
  lastRun: null,
  pagination: {
    page: 1,
    limit: 10,
    total: 0,
    totalPages: 0,
  },
};

const matchingSlice = createSlice({
  name: 'matching',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    clearExplanation: (state) => {
      state.explanation = null;
    },
    clearResults: (state) => {
      state.results = [];
    },
    setPagination: (state, action) => {
      state.pagination = { ...state.pagination, ...action.payload };
    },
  },
  extraReducers: (builder) => {
    builder
      // Run matching
      .addCase(runMatching.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(runMatching.fulfilled, (state, action) => {
        state.loading = false;
        state.results = action.payload.results || [];
        state.lastRun = new Date().toISOString();
        if (action.payload.pagination) {
          state.pagination = action.payload.pagination;
        }
      })
      .addCase(runMatching.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Fetch matching results
      .addCase(fetchMatchingResults.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchMatchingResults.fulfilled, (state, action) => {
        state.loading = false;
        state.results = action.payload.results || action.payload;
        if (action.payload.pagination) {
          state.pagination = action.payload.pagination;
        }
      })
      .addCase(fetchMatchingResults.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Fetch matching stats
      .addCase(fetchMatchingStats.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchMatchingStats.fulfilled, (state, action) => {
        state.loading = false;
        state.stats = action.payload;
      })
      .addCase(fetchMatchingStats.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Get matching explanation
      .addCase(getMatchingExplanation.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(getMatchingExplanation.fulfilled, (state, action) => {
        state.loading = false;
        state.explanation = action.payload;
      })
      .addCase(getMatchingExplanation.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const { clearError, clearExplanation, clearResults, setPagination } = matchingSlice.actions;
export default matchingSlice.reducer;
