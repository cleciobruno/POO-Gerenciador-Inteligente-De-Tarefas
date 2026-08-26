import { createRouter, createWebHistory } from "vue-router";

import CadastroView from "../views/CadastroView.vue";
import HomeView from "../views/HomeView.vue";
import LoginView from "../views/LoginView.vue";
import ProjetoDetalheView from "../views/ProjetoDetalheView.vue";
import RelatorioView from "../views/RelatorioView.vue";
import { authStore } from "../store/auth";

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", redirect: { name: "login" } },
    { path: "/login", name: "login", component: LoginView },
    { path: "/cadastro", name: "cadastro", component: CadastroView },
    { path: "/home", name: "home", component: HomeView, meta: { requerLogin: true } },
    {
      path: "/projetos/:id",
      name: "projeto",
      component: ProjetoDetalheView,
      meta: { requerLogin: true },
    },
    { path: "/relatorio", name: "relatorio", component: RelatorioView, meta: { requerLogin: true } },
  ],
});

router.beforeEach((to) => {
  if (to.meta.requerLogin && !authStore.usuario) {
    return { name: "login" };
  }
});

export default router;
