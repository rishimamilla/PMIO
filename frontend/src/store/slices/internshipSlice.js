import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

// Async thunks
export const fetchInternships = createAsyncThunk(
  'internship/fetchInternships',
  async (filters = {}, { rejectWithValue }) => {
    try {
      const response = await api.get('/internships', { params: filters });
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch internships');
    }
  }
);

export const fetchInternshipById = createAsyncThunk(
  'internship/fetchById',
  async (id, { rejectWithValue }) => {
    try {
      const response = await api.get(`/internships/${id}`);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch internship');
    }
  }
);

export const searchInternships = createAsyncThunk(
  'internship/search',
  async (searchParams, { rejectWithValue }) => {
    try {
      const response = await api.get('/internships/search', { params: searchParams });
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to search internships');
    }
  }
);

const initialState = {
  internships: [],
  currentInternship: null,
  searchResults: [],
  loading: false,
  error: null,
  pagination: {
    page: 1,
    limit: 10,
    total: 0,
    totalPages: 0,
  },
};

const internshipSlice = createSlice({
  name: 'internship',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    clearCurrentInternship: (state) => {
      state.currentInternship = null;
    },
    clearSearchResults: (state) => {
      state.searchResults = [];
    },
    setPagination: (state, action) => {
      state.pagination = { ...state.pagination, ...action.payload };
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch internships
      .addCase(fetchInternships.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchInternships.fulfilled, (state, action) => {
        state.loading = false;
        state.internships = action.payload.internships || action.payload;
        if (action.payload.pagination) {
          state.pagination = action.payload.pagination;
        }
      })
      .addCase(fetchInternships.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Fetch internship by ID
      .addCase(fetchInternshipById.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchInternshipById.fulfilled, (state, action) => {
        state.loading = false;
        state.currentInternship = action.payload;
      })
      .addCase(fetchInternshipById.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Search internships
      .addCase(searchInternships.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(searchInternships.fulfilled, (state, action) => {
        state.loading = false;
        state.searchResults = action.payload.internships || action.payload;
        if (action.payload.pagination) {
          state.pagination = action.payload.pagination;
        }
      })
      .addCase(searchInternships.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const { clearError, clearCurrentInternship, clearSearchResults, setPagination } = internshipSlice.actions;
export default internshipSlice.reducer;
