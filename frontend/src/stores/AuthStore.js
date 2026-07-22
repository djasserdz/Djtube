import { defineStore } from 'pinia'
import api from '../service/api'
import { ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token'))

  async function login(cred) {
    const { data } = await api.post("v1/auth/login", {
      email: cred.email,
      password: cred.password,
    });

    token.value = data.access_token;
    user.value = data.user;

    localStorage.setItem("token", data.access_token);

    return data;
  }

  async function register(cred) {
    const { data } = await api.post('v1/auth/register', {
      email: cred.email,
      username: cred.username,
      password: cred.password,
    });

    // Auto-login after a successful registration.
    token.value = data.access_token;
    user.value = data.user;

    if (data.access_token) {
      localStorage.setItem("token", data.access_token);
    }

    return data;
  }

  async function fetchUser() {
    const { data } = await api.get('v1/auth/me')
    user.value = data
    return data
  }

  async function logout() {
    try {
      await api.post("v1/auth/logout");
    } finally {
      token.value = null;
      user.value = null;
      localStorage.removeItem("token");
    }
  }

  return {
    user,
    token,
    login,
    register,
    fetchUser,
    logout,
  };
})