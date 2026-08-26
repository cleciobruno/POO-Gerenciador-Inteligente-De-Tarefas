<script setup>
import { useRouter } from "vue-router";

import { authStore } from "../store/auth";

const router = useRouter();

function sair() {
  authStore.logout();
  router.push({ name: "login" });
}
</script>

<template>
  <header class="navbar">
    <div class="navbar-conteudo">
      <router-link :to="{ name: 'home' }" class="marca">Gestao de Projetos</router-link>

      <nav class="links">
        <router-link :to="{ name: 'home' }">Projetos</router-link>
        <router-link :to="{ name: 'relatorio' }">Relatorio</router-link>
      </nav>

      <div class="usuario">
        <span class="nome-usuario">{{ authStore.usuario?.nome }}</span>
        <button class="btn btn-outline" @click="sair">Sair</button>
      </div>
    </div>
  </header>
</template>

<style scoped>
.navbar {
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
}

.navbar-conteudo {
  max-width: 880px;
  margin: 0 auto;
  padding: 1rem 1.5rem;
  display: flex;
  align-items: center;
  gap: 2rem;
}

.marca {
  font-weight: 700;
  color: var(--color-text);
  font-size: 1.05rem;
}

.marca:hover {
  text-decoration: none;
}

.links {
  display: flex;
  gap: 1.25rem;
  flex: 1;
}

.links a {
  color: var(--color-text-muted);
  font-weight: 500;
  font-size: 0.9rem;
}

.links a:hover {
  color: var(--color-text);
  text-decoration: none;
}

.links a.router-link-exact-active {
  color: var(--color-primary);
}

.usuario {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.nome-usuario {
  font-size: 0.85rem;
  color: var(--color-text-muted);
}

@media (max-width: 560px) {
  .navbar-conteudo {
    flex-wrap: wrap;
    gap: 0.75rem;
  }

  .nome-usuario {
    display: none;
  }
}
</style>
