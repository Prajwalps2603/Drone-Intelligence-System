const API_BASE_URL = 'http://localhost:8000';

const DEFAULT_PROFILE = {
  name: "Prajwal M P",
  role: "Drone Intelligence Admin",
  email: "prajwal@example.com",
  initials: "PM",
  badge: "Pro Member"
};

const DEFAULT_STATS = {
  queries: 127,
  calculations: 43,
  reports: 18
};


async function fetchWithTimeout(url, timeout = 3000) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeout);
  
  try {
    const response = await fetch(url, { signal: controller.signal });
    clearTimeout(timeoutId);
    return response;
  } catch (error) {
    clearTimeout(timeoutId);
    throw error;
  }
}


export async function fetchProfile() {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/api/profile`, 3000);
    
    if (!response.ok) {
      throw new Error(`Failed to fetch profile: ${response.status}`);
    }
    
    const data = await response.json();
    
    localStorage.setItem('drone_profile', JSON.stringify(data));
    localStorage.setItem('drone_profile_timestamp', Date.now().toString());
    
    return data;
  } catch (error) {
    console.warn('Backend unavailable, using cached/default profile:', error.message);
    
    const cached = localStorage.getItem('drone_profile');
    if (cached) {
      try {
        return JSON.parse(cached);
      } catch (e) {
      }
    }
    
    return DEFAULT_PROFILE;
  }
}


export async function fetchDashboardStats() {
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/api/dashboard`, 3000);
    
    if (!response.ok) {
      throw new Error(`Failed to fetch dashboard stats: ${response.status}`);
    }
    
    const data = await response.json();
    
    localStorage.setItem('drone_stats', JSON.stringify(data));
    localStorage.setItem('drone_stats_timestamp', Date.now().toString());
    
    return data;
  } catch (error) {
    console.warn('Backend unavailable, using cached/default stats:', error.message);
    
    const cached = localStorage.getItem('drone_stats');
    if (cached) {
      try {
        return JSON.parse(cached);
      } catch (e) {
      }
    }
    
    return DEFAULT_STATS;
  }
}
