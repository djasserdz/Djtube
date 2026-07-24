import { defineStore } from 'pinia'
import api from '../service/api'
import { ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token'))
  let tokenCheckInterval = null

  // Function to decode JWT token and get expiration
  function getTokenExpiration(token) {
    if (!token) return null
    try {
      const payload = token.split('.')[1]
      const decoded = JSON.parse(atob(payload))
      return decoded.exp ? decoded.exp * 1000 : null // Convert to milliseconds
    } catch (e) {
      console.error('Error decoding token:', e)
      return null
    }
  }

  // Function to check if token is expired
  function isTokenExpired(token) {
    const expiration = getTokenExpiration(token)
    if (!expiration) return true // Invalid token = expired
    return Date.now() >= expiration
  }

  // Function to start token expiration check
  function startTokenCheck() {
    if (tokenCheckInterval) {
      clearInterval(tokenCheckInterval)
    }

    if (!token.value) return

    const expiration = getTokenExpiration(token.value)
    if (!expiration) return

    const timeUntilExpiration = expiration - Date.now()

    // If token is already expired, logout immediately
    if (timeUntilExpiration <= 0) {
      logout()
      return
    }

    // Set timeout to logout when token expires
    tokenCheckInterval = setTimeout(() => {
      console.log('Token expired, logging out...')
      logout()
    }, timeUntilExpiration)
  }

  // Function to clear token check interval
  function clearTokenCheck() {
    if (tokenCheckInterval) {
      clearTimeout(tokenCheckInterval)
      tokenCheckInterval = null
    }
  }

  async function login(cred) {
    const { data } = await api.post("v1/auth/login", {
      email: cred.email,
      password: cred.password,
    });

    token.value = data.access_token;
    user.value = data.user;

    localStorage.setItem("token", data.access_token);

    // Start token expiration check
    startTokenCheck()

    return data;
  }

  async function register(cred) {
    const { data } = await api.post('v1/auth/register', {
      email: cred.email,
      username: cred.username,
      password: cred.password,
    });

    // Don't auto-login after registration
    // User needs to verify email first, then login
    return data;
  }

  async function fetchUser() {
    // Check if token is expired before making request
    if (token.value && isTokenExpired(token.value)) {
      logout()
      throw new Error('Token expired')
    }

    const { data } = await api.get('v1/auth/me')
    user.value = data
    return data
  }

  async function logout() {
    clearTokenCheck()
    try {
      await api.post("v1/auth/logout");
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      token.value = null;
      user.value = null;
      localStorage.removeItem("token");
    }
  }

  // Initialize token check on store creation
  function initializeAuth() {
    if (token.value) {
      if (isTokenExpired(token.value)) {
        logout()
      } else {
        // Try to fetch user data if we have a token but no user
        if (!user.value) {
          fetchUser().catch(error => {
            console.error('Failed to fetch user during initialization:', error)
            // If fetch fails, the token might be invalid
            logout()
          })
        }
        // Only start token check if we successfully have user data
        if (user.value) {
          startTokenCheck()
        }
      }
    }
  }

  // Call initialization
  initializeAuth()

  return {
    user,
    token,
    login,
    register,
    fetchUser,
    logout,
    isTokenExpired,
  };
})