// src/router/index.js
import { createRouter, createWebHistory } from "vue-router";

import Home from "../pages/Home.vue";
import Login from "../pages/Login.vue";
import Register from "../pages/Register.vue"
import Test from "../pages/test.vue";
import Profile from "../pages/Profile.vue";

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
    component : Profile
  }
];

export const router = createRouter({
  history: createWebHistory(),
  routes,
});