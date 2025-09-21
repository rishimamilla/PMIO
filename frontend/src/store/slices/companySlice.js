import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import api from '../../services/api';

// Async thunks
export const fetchCompanyProfile = createAsyncThunk(
  'company/fetchProfile',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/companies/profile');
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch profile');
    }
  }
);

export const updateCompanyProfile = createAsyncThunk(
  'company/updateProfile',
  async (profileData, { rejectWithValue }) => {
    try {
      const response = await api.put('/companies/profile', profileData);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to update profile');
    }
  }
);

export const fetchCompanyInternships = createAsyncThunk(
  'company/fetchInternships',
  async (_, { rejectWithValue }) => {
    try {
      const response = await api.get('/companies/internships');
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to fetch internships');
    }
  }
);

export const createInternship = createAsyncThunk(
  'company/createInternship',
  async (internshipData, { rejectWithValue }) => {
    try {
      const response = await api.post('/companies/internships', internshipData);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to create internship');
    }
  }
);

export const updateInternship = createAsyncThunk(
  'company/updateInternship',
  async ({ id, data }, { rejectWithValue }) => {
    try {
      const response = await api.put(`/companies/internships/${id}`, data);
      return response.data;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to update internship');
    }
  }
);

export const deleteInternship = createAsyncThunk(
  'company/deleteInternship',
  async (id, { rejectWithValue }) => {
    try {
      await api.delete(`/companies/internships/${id}`);
      return id;
    } catch (error) {
      return rejectWithValue(error.response?.data?.message || 'Failed to delete internship');
    }
  }
);

const initialState = {
  profile: null,
  internships: [],
  loading: false,
  error: null,
};

const companySlice = createSlice({
  name: 'company',
  initialState,
  reducers: {
    clearError: (state) => {
      state.error = null;
    },
    clearProfile: (state) => {
      state.profile = null;
      state.internships = [];
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch profile
      .addCase(fetchCompanyProfile.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchCompanyProfile.fulfilled, (state, action) => {
        state.loading = false;
        state.profile = action.payload;
      })
      .addCase(fetchCompanyProfile.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Update profile
      .addCase(updateCompanyProfile.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(updateCompanyProfile.fulfilled, (state, action) => {
        state.loading = false;
        state.profile = action.payload;
      })
      .addCase(updateCompanyProfile.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Fetch internships
      .addCase(fetchCompanyInternships.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(fetchCompanyInternships.fulfilled, (state, action) => {
        state.loading = false;
        state.internships = action.payload;
      })
      .addCase(fetchCompanyInternships.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Create internship
      .addCase(createInternship.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(createInternship.fulfilled, (state, action) => {
        state.loading = false;
        state.internships.push(action.payload);
      })
      .addCase(createInternship.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Update internship
      .addCase(updateInternship.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(updateInternship.fulfilled, (state, action) => {
        state.loading = false;
        const index = state.internships.findIndex(internship => internship.id === action.payload.id);
        if (index !== -1) {
          state.internships[index] = action.payload;
        }
      })
      .addCase(updateInternship.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      })
      // Delete internship
      .addCase(deleteInternship.pending, (state) => {
        state.loading = true;
        state.error = null;
      })
      .addCase(deleteInternship.fulfilled, (state, action) => {
        state.loading = false;
        state.internships = state.internships.filter(internship => internship.id !== action.payload);
      })
      .addCase(deleteInternship.rejected, (state, action) => {
        state.loading = false;
        state.error = action.payload;
      });
  },
});

export const { clearError, clearProfile } = companySlice.actions;
export default companySlice.reducer;
