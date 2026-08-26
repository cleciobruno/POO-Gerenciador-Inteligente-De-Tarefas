<script setup>
import { reactive, ref } from "vue";
import { useRouter } from "vue-router";

import usuarioService from "../services/UsuarioService";
import { authStore } from "../store/auth";

const router = useRouter();

const form = reactive({
  email: "",
  senha: "",
});

const erro = ref("");
const carregando = ref(false);

async function entrar() {
  erro.value = "";
  carregando.value = true;
  try {
    const usuario = await usuarioService.login({ ...form });
    authStore.definirUsuario(usuario);
    router.push({ name: "home" });
  } catch (e) {
    erro.value = e.response?.data?.detail || "Erro ao entrar";
  } finally {
    carregando.value = false;
  }
}
</script>

<template>
  <div class="tela-auth">
    <div class="card cartao-auth">
      <div class="cabecalho">
        <h1>Bem-vindo de volta</h1>
        <p class="texto-apagado">Entre para gerenciar seus projetos</p>
      </div>

      <form class="formulario" @submit.prevent="entrar">
        <div>
          <label class="label">Email</label>
          <input v-model="form.email" class="input" type="email" placeholder="voce@email.com" required />
        </div>

        <div>
          <label class="label">Senha</label>
          <input v-model="form.senha" class="input" type="password" placeholder="********" required />
        </div>

        <p v-if="erro" class="mensagem-erro">{{ erro }}</p>

        <button class="btn btn-primary btn-block" type="submit" :disabled="carregando">
          {{ carregando ? "Entrando..." : "Entrar" }}
        </button>
      </form>

      <p class="rodape">
        Nao tem conta?
        <router-link :to="{ name: 'cadastro' }">Cadastre-se</router-link>
      </p>
    </div>
  </div>
</template>

<style scoped>
.tela-auth {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
  background: linear-gradient(160deg, var(--color-primary-soft) 0%, var(--color-bg) 45%);
}

.cartao-auth {
  width: 100%;
  max-width: 380px;
}

.cabecalho {
  margin-bottom: 1.5rem;
}

.cabecalho h1 {
  font-size: 1.5rem;
  margin: 0 0 0.35rem;
}

.cabecalho p {
  margin: 0;
}

.formulario {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.rodape {
  margin: 1.5rem 0 0;
  text-align: center;
  font-size: 0.85rem;
  color: var(--color-text-muted);
}
</style>
