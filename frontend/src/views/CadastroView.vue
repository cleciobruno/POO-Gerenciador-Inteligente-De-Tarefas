<script setup>
import { reactive, ref } from "vue";

import usuarioService from "../services/UsuarioService";

const form = reactive({
  nome: "",
  email: "",
  senha: "",
});

const erro = ref("");
const sucesso = ref(false);
const carregando = ref(false);

async function cadastrar() {
  erro.value = "";
  carregando.value = true;
  try {
    await usuarioService.cadastrar({ ...form });
    sucesso.value = true;
    form.nome = "";
    form.email = "";
    form.senha = "";
  } catch (e) {
    erro.value = e.response?.data?.detail || "Erro ao cadastrar usuario";
  } finally {
    carregando.value = false;
  }
}
</script>

<template>
  <div class="tela-auth">
    <div class="card cartao-auth">
      <div class="cabecalho">
        <h1>Criar conta</h1>
        <p class="texto-apagado">Cadastre-se para comecar a organizar seus projetos</p>
      </div>

      <form class="formulario" @submit.prevent="cadastrar">
        <div>
          <label class="label">Nome</label>
          <input v-model="form.nome" class="input" type="text" placeholder="Seu nome" required />
        </div>

        <div>
          <label class="label">Email</label>
          <input v-model="form.email" class="input" type="email" placeholder="voce@email.com" required />
        </div>

        <div>
          <label class="label">Senha</label>
          <input v-model="form.senha" class="input" type="password" placeholder="********" required />
        </div>

        <p v-if="erro" class="mensagem-erro">{{ erro }}</p>
        <p v-if="sucesso" class="mensagem-sucesso">Usuario cadastrado com sucesso!</p>

        <button class="btn btn-primary btn-block" type="submit" :disabled="carregando">
          {{ carregando ? "Salvando..." : "Cadastrar" }}
        </button>
      </form>

      <p class="rodape">
        Ja tem conta?
        <router-link :to="{ name: 'login' }">Entrar</router-link>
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
