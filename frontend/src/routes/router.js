// src/router/index.js
import { createRouter, createWebHistory } from "vue-router";

import Home from "../pages/Home.vue";
import Login from "../pages/Login.vue";
import Register from "../pages/Register.vue"
import Test from "../pages/test.vue";
import Profile from "../pages/Profile.vue";
import VerifyEmail from "../pages/VerifyEmail.vue";
import EmailVerify from "../pages/EmailVerify.vue";
import ForgotPassword from "../pages/ForgotPassword.vue";
import { compile } from "vue";
import ChannelForm from "../pages/ChannelForm.vue";
import ChannelManagement from "../pages/ChannelManagement.vue";
import Channel from "../pages/Channel.vue"
import ChannelStats from "../pages/ChannelStats.vue";
import VideoForm from "../pages/VideoForm.vue";
import VideoPage from "../pages/VideoPage.vue";
import { useAuthStore } from "../stores/AuthStore";

const routes = [
  {
    path: "/",
    redirect: "/home",
  },
  {
    path: "/home",
    name: "home",
    component: Home,
  },
  {
   path :"/register",
   name : "register",
   component : Register
  },
  {
    path: "/login",
    name: "login",
    component: Login,
  },
  {
    path:"/test",
    name : "test",
    component : Test
  },
  {
    path :"/profile",
    name : "profile",
    component : Profile,
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : '/verify-email',
    name : "email",
    component : VerifyEmail,
    meta: { requiresAuth: true, requiresUnverifiedEmail: true }
  },
  {
    path : '/api/v1/email/verify',
    name : "emailVerify",
    component : EmailVerify
  },
  {
    path : '/forgot-password',
    name : "forgotPaswword",
    component : ForgotPassword
  },
  {
    path : "/create-channel",
    name : "create-channel",
    component : ChannelForm,
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : "/channel-management",
    name : "channel-management",
    component : ChannelManagement,
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : "/library",
    name : "library",
    component : Home, 
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : "/channel/:handle",
    name : "channel",
    component : Channel
  },
  {
    path : "/channel/:id",
    name : "channel-by-id",
    component : Channel
  },
  {
    path : "/channel-stats",
    name : "channel-stats",
    component : ChannelStats,
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : "/upload-video",
    name : "upload-video",
    component : VideoForm,
    meta: { requiresAuth: true, requiresVerifiedEmail: true }
  },
  {
    path : "/video/:videoId",
    name : "video",
    component : VideoPage
  }
];

export const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Navigation guard for authentication and email verification
router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore()
  
  // If we have a token but no user data, try to fetch it
  if (authStore.token && !authStore.user) {
    try {
      await authStore.fetchUser()
    } catch (error) {
      console.error('Failed to fetch user data:', error)
      // If fetch fails, token might be invalid, clear it
      authStore.logout()
    }
  }

  const isAuthenticated = !!authStore.token && !!authStore.user
  const isEmailVerified = !!authStore.user?.email_verified_at

  // Check if route requires authentication
  if (to.meta.requiresAuth && !isAuthenticated) {
    next({ path: '/login', query: { redirect: to.fullPath } })
    return
  }

  // Check if route requires verified email
  if (to.meta.requiresVerifiedEmail && isAuthenticated && !isEmailVerified) {
    next('/verify-email')
    return
  }

  // Check if route requires unverified email (should not be accessible if email is verified)
  if (to.meta.requiresUnverifiedEmail && isAuthenticated && isEmailVerified) {
    next('/home')
    return
  }

  // Allow navigation
  next()
})