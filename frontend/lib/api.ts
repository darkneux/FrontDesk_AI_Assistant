const API_URL = process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000";
const API_BASE = `${API_URL}/api/v1`;

// Helper function to get auth token
const getAuthToken = (): string | null => {
  if (typeof window === "undefined") return null;
  const token = localStorage.getItem("auth_token");
  // Return null if token is empty string or whitespace
  return token && token.trim() ? token : null;
};

// Helper function to create headers with auth
const createHeaders = (includeAuth = true): HeadersInit => {
  const headers: HeadersInit = {
    "Content-Type": "application/json",
  };
  
  if (includeAuth) {
    const token = getAuthToken();
    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }
  }
  
  return headers;
};

// Helper function to handle API calls
const apiCall = async (url: string, options: RequestInit = {}) => {
  try {
    // Ensure Authorization header is preserved even if options.headers is provided
    const authHeaders = createHeaders(true);
    
    // Verify token exists for authenticated endpoints (those that require auth)
    // Check if this is likely an authenticated endpoint (not login/signup)
    const isAuthEndpoint = !url.includes('/auth/login') && !url.includes('/auth/signup');
    if (isAuthEndpoint) {
      const token = getAuthToken();
      // Check if Authorization header was added (token exists)
      // createHeaders returns a plain object, so we can check directly
      const hasAuthHeader = 'Authorization' in (authHeaders as Record<string, string>);
      
      if (!token || !hasAuthHeader) {
        // Clear any stale user data
        if (typeof window !== "undefined") {
          localStorage.removeItem("user_email");
          localStorage.removeItem("user_name");
          localStorage.removeItem("user_role");
        }
        throw new Error("No authentication token found. Please log in again.");
      }
    }
    
    // Merge headers properly - ensure auth headers are always included
    let mergedHeaders: HeadersInit;
    if (options.headers instanceof Headers) {
      // If Headers object, convert to plain object first
      const headersObj: Record<string, string> = {};
      options.headers.forEach((value, key) => {
        headersObj[key] = value;
      });
      mergedHeaders = { ...authHeaders, ...headersObj };
    } else if (options.headers) {
      // If plain object or array, merge normally
      mergedHeaders = { ...authHeaders, ...options.headers };
    } else {
      // No headers provided, use auth headers only
      mergedHeaders = authHeaders;
    }
    
    const response = await fetch(url, {
      ...options,
      headers: mergedHeaders,
    });

    if (!response.ok) {
      if (response.status === 401 || response.status === 403) {
        // Clear invalid token
        if (typeof window !== "undefined") {
          localStorage.removeItem("auth_token");
          localStorage.removeItem("user_email");
          localStorage.removeItem("user_name");
          localStorage.removeItem("user_role");
        }
        throw new Error("Authentication required");
      }
      
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || errorData.message || `HTTP error! status: ${response.status}`);
    }

    return response.json();
  } catch (error) {
    // Handle network errors gracefully
    if (error instanceof TypeError && error.message === "Failed to fetch") {
      // Create a custom error that can be caught and handled gracefully
      const networkError = new Error("Network error: Unable to connect to server");
      (networkError as any).isNetworkError = true;
      (networkError as any).url = url;
      throw networkError;
    }
    throw error;
  }
};


// Authentication functions
export const login = async (username: string, password: string) => {
  const response = await fetch(`${API_BASE}/auth/login`, {
    method: "POST",
    headers: createHeaders(false),
    body: JSON.stringify({ username, password }),
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Login failed");
  }
  
  const data = await response.json();
  
  // Store token and user info
  if (data.access_token) {
    localStorage.setItem("auth_token", data.access_token);
    if (data.data) {
      localStorage.setItem("user_email", data.data.email || data.data.username || "");
      localStorage.setItem("user_name", data.data.full_name || data.data.username || "");
      localStorage.setItem("user_role", data.data.role || "supervisor");
    }
  }
  
  return data;
};

export const signup = async (username: string, email: string, password: string, full_name?: string) => {
  const response = await fetch(`${API_BASE}/auth/signup`, {
    method: "POST",
    headers: createHeaders(false),
    body: JSON.stringify({ username, email, password, full_name }),
  });
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Signup failed");
  }
  
  return response.json();
};

export const getCurrentUser = async () => {
  const token = getAuthToken();
  if (!token) {
    throw new Error("No authentication token found");
  }
  
  return await apiCall(`${API_BASE}/auth/me`);
};

export const logout = () => {
  localStorage.removeItem("auth_token");
  localStorage.removeItem("user_email");
  localStorage.removeItem("user_name");
  localStorage.removeItem("user_role");
};

export const fetchHelpRequests = async (status?: "Pending" | "Resolved" | "Delivered") => {
  try {
    const url = status 
      ? `${API_BASE}/requests?status=${status}`
      : `${API_BASE}/requests`;
    const data = await apiCall(url);
    if (data && Array.isArray(data)) {
      // Map backend response to frontend format
      return data.map((req: any) => {
        // Map backend status to frontend status
        let status = req.status.toLowerCase()
        // Backend has: Pending, Resolved, Delivered
        // Frontend expects: pending, resolved, unresolved
        if (status === "delivered") {
          status = "resolved" // Treat delivered as resolved
        }
        
        return {
          id: req.id.toString(),
          question: req.question_text,
          caller_id: req.customer_identifier,
          status: status,
          created_at: req.created_at,
          supervisor_answer: req.supervisor_answer || null,
          resolved_at: req.resolved_at || null,
          priority: "medium", // Backend doesn't have priority yet
        }
      });
    }
  } catch (error) {
    console.error("Failed to fetch help requests:", error);
  }
  return [];
};

export const resolveHelpRequest = async (requestId: string, answer: string) => {
  return await apiCall(`${API_BASE}/requests/${requestId}/resolve`, {
    method: "POST",
    body: JSON.stringify({ answer }),
  });
};

export const fetchKnowledgeBaseArticles = async () => {
  try {
    const data = await apiCall(`${API_BASE}/knowledge`);
    if (data && Array.isArray(data) && data.length > 0) {
      return data.map((entry: any) => ({
        id: entry.id.toString(),
        question: entry.question,
        answer: entry.answer,
        source: entry.source || "manual", // Use backend source if available
        created_at: entry.created_at,
      }));
    }
  } catch (error) {
    console.error("Failed to fetch knowledge base:", error);
  }
  return [];
};

export const createKnowledgeBaseArticle = async (article: { question: string; answer: string; source?: string }) => {
  return await apiCall(`${API_BASE}/knowledge`, {
    method: "POST",
    body: JSON.stringify({
      question: article.question,
      answer: article.answer,
    }),
  });
};

export const searchKnowledgeBaseArticles = async (query: string) => {
  try {
    const data = await apiCall(`${API_BASE}/knowledge/search`, {
      method: "POST",
      body: JSON.stringify({ query, limit: 10 }),
    });
    if (data && Array.isArray(data)) {
      return data.map((entry: any) => ({
        id: entry.id.toString(),
        question: entry.question,
        answer: entry.answer,
        source: entry.source || "manual",
        created_at: entry.created_at,
      }));
    }
    return [];
  } catch (error) {
    console.error("Failed to search knowledge base:", error);
    return [];
  }
};

export const fetchTotalHelpRequestsCount = async () => {
  try {
    const data = await apiCall(`${API_BASE}/requests`);
    return data && Array.isArray(data) ? data.length : 0;
  } catch (error: any) {
    if (error.message && !error.message.includes("Unable to connect")) {
      console.error("Failed to fetch total requests:", error.message);
    }
    return 0;
  }
};

export const fetchResolvedHelpRequestsCount = async () => {
  try {
    const data = await apiCall(`${API_BASE}/requests?status=Resolved`);
    return data && Array.isArray(data) ? data.length : 0;
  } catch (error: any) {
    if (error.message && !error.message.includes("Unable to connect")) {
      console.error("Failed to fetch resolved requests:", error.message);
    }
    return 0;
  }
};

export const fetchPendingHelpRequestsCount = async () => {
  try {
    const data = await apiCall(`${API_BASE}/requests?status=Pending`);
    return data && Array.isArray(data) ? data.length : 0;
  } catch (error: any) {
    if (error.message && !error.message.includes("Unable to connect")) {
      console.error("Failed to fetch pending requests:", error.message);
    }
    return 0;
  }
};

export const fetchSupervisors = async () => {
  try {
    const data = await apiCall(`${API_BASE}/auth/users?role=supervisor`);
    if (data && Array.isArray(data) && data.length > 0) {
      return data.map((user: any) => ({
        id: user.id.toString(),
        name: user.full_name || user.username,
        username: user.username,
        email: user.email,
        phone: "", // Backend doesn't have phone yet
        location: "", // Backend doesn't have location yet
        activeTickets: user.active_tickets || 0,
        resolvedToday: user.resolved_today || 0,
        is_supervisor: user.role === "supervisor"
      }));
    }
  } catch (error) {
    console.error("Failed to fetch supervisors:", error);
  }
  return [];
};

export const fetchTotalKnowledgeBaseArticlesCount = async () => {
  try {
    const data = await apiCall(`${API_BASE}/knowledge`);
    return data && Array.isArray(data) ? data.length : 0;
  } catch (error: any) {
    if (error.message && !error.message.includes("Unable to connect")) {
      console.error("Failed to fetch total KB count:", error.message);
    }
    return 0;
  }
};

export const fetchLearnedKnowledgeBaseArticlesCount = async () => {
  try {
    const data = await apiCall(`${API_BASE}/knowledge`);
    if (data && Array.isArray(data)) {
      return data.filter((kb: any) => kb.source === 'ai' || kb.source === 'AI').length;
    }
    return 0;
  } catch (error: any) {
    if (error.message && !error.message.includes("Unable to connect")) {
      console.error("Failed to fetch learned KB count:", error.message);
    }
    return 0;
  }
};

// Admin approval functions
export const fetchPendingUsers = async () => {
  try {
    const data = await apiCall(`${API_BASE}/auth/users/pending`);
    if (data && Array.isArray(data)) {
      // Map backend format to frontend format
      return data.map((user: any) => ({
        id: user.id.toString(),
        email: user.email || "",
        name: user.full_name || user.username || "",
        role: user.role || "supervisor",
        is_active: user.status === "approved",
        is_approved: user.status === "approved",
        last_login: null, // Backend doesn't track last login yet
        created_at: user.created_at || new Date().toISOString(),
      }));
    }
    return [];
  } catch (error) {
    console.error("Failed to fetch pending users:", error);
    return [];
  }
};

export const approveUser = async (userId: string, approved: boolean = true) => {
  return await apiCall(`${API_BASE}/auth/users/${userId}/approve`, {
    method: "POST",
    body: JSON.stringify({ status: approved ? "approved" : "rejected" }),
  });
};

export const fetchResponseTimeBreakdown = async () => {
  try {
    const data = await apiCall(`${API_BASE}/analytics/response-time-breakdown`);
    // Ensure we return the correct format
    if (data && typeof data === 'object') {
      return {
        "0-5min": data["0-5min"] || 0,
        "5-15min": data["5-15min"] || 0,
        "15-30min": data["15-30min"] || 0,
        "30min+": data["30min+"] || 0
      };
    }
    return {
      "0-5min": 0,
      "5-15min": 0,
      "15-30min": 0,
      "30min+": 0
    };
  } catch (error: any) {
    // Silently handle network/connection errors - return default values
    // This prevents UI crashes when backend is unavailable
    const isNetworkError = (error as any)?.isNetworkError === true;
    const isConnectionError = error.message && (
      error.message.includes("Unable to connect") ||
      error.message.includes("Network error") ||
      error.message.includes("Failed to fetch") ||
      error instanceof TypeError
    );
    
    if (isNetworkError || isConnectionError) {
      // Don't log network errors to avoid console spam
      // Just return empty data gracefully
      return {
        "0-5min": 0,
        "5-15min": 0,
        "15-30min": 0,
        "30min+": 0
      };
    }
    
    // Log other errors (auth errors, etc.) for debugging
    console.error("Failed to fetch response time breakdown:", error);
    return {
      "0-5min": 0,
      "5-15min": 0,
      "15-30min": 0,
      "30min+": 0
    };
  }
};
