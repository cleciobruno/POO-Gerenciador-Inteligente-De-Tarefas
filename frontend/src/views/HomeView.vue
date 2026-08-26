<script setup>
import { onMounted, ref } from "vue";

import NavBar from "../components/NavBar.vue";
import projetoService from "../services/ProjetoService";
import { authStore } from "../store/auth";

const projetos = ref([]);
const novoNome = ref("");
const erro = ref("");
const carregando = ref(true);

async function carregar() {
  carregando.value = true;
  projetos.value = await projetoService.listar(authStore.usuario.id);
  carregando.value = false;
}

async function criar() {
  erro.value = "";
  try {
    await projetoService.criar(novoNome.value, authStore.usuario.id);
    novoNome.value = "";
    await carregar();
  } catch (e) {
    erro.value = e.response?.data?.detail || "Erro ao criar projeto";
  }
}

async function remover(projetoId) {
  await projetoService.remover(projetoId);
  await carregar();
}

onMounted(carregar);
</script>

<template>
  <div>
    <NavBar />

    <main class="page">
      <div class="cabecalho-pagina">
        <div>
          <h1>Meus Projetos</h1>
          <p class="texto-apagado">Organize seus projetos e acompanhe o progresso</p>
        </div>
      </div>

      <form class="card formulario-inline" @submit.prevent="criar">
        <input v-model="novoNome" class="input" type="text" placeholder="Nome do novo projeto" required />
        <button class="btn btn-primary" type="submit">+ Criar Projeto</button>
      </form>

      <p v-if="erro" class="mensagem-erro">{{ erro }}</p>

      <p v-if="carregando" class="texto-apagado">Carregando...</p>

      <div v-else-if="projetos.length" class="grade-projetos">
        <div v-for="projeto in projetos" :key="projeto.id" class="card projeto-card">
          <div class="projeto-topo">
            <router-link :to="{ name: 'projeto', params: { id: projeto.id } }" class="projeto-nome">
              {{ projeto.nome }}
            </router-link>
            <button class="btn btn-danger" @click="remover(projeto.id)">Remover</button>
          </div>

          <div class="progresso">
            <div class="barra">
              <div class="preenchida" :style="{ width: `${projeto.percentual_conclusao}%` }"></div>
            </div>
            <span class="percentual">{{ projeto.percentual_conclusao }}%</span>
          </div>

          <p class="texto-apagado detalhe-tarefas">
            {{ projeto.tarefas_concluidas }} de {{ projeto.total_tarefas }} tarefas concluidas
          </p>
        </div>
      </div>

      <div v-else class="card estado-vazio">
        <p>Nenhum projeto cadastrado ainda.</p>
        <p class="texto-apagado">Crie o primeiro projeto usando o formulario acima.</p>
      </div>
    </main>
  </div>
</template>

<style scoped>
.cabecalho-pagina {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 1.5rem;
}

.cabecalho-pagina h1 {
  font-size: 1.6rem;
  margin: 0 0 0.25rem;
}

.cabecalho-pagina p {
  margin: 0;
}

.formulario-inline {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.formulario-inline .input {
  flex: 1;
}

.grade-projetos {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 1rem;
}

.projeto-card {
  display: flex;
  flex-direction: column;
  gap: 0.9rem;
  transition: box-shadow 0.15s ease, transform 0.15s ease;
}

.projeto-card:hover {
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}

.projeto-topo {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.5rem;
}

.projeto-nome {
  font-weight: 600;
  font-size: 1.05rem;
  color: var(--color-text);
}

.projeto-nome:hover {
  color: var(--color-primary);
  text-decoration: none;
}

.progresso {
  display: flex;
  align-items: center;
  gap: 0.6rem;
}

.barra {
  flex: 1;
  height: 8px;
  background: #eef0f5;
  border-radius: 999px;
  overflow: hidden;
}

.preenchida {
  height: 100%;
  background: var(--color-primary);
  border-radius: 999px;
  transition: width 0.3s ease;
}

.percentual {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--color-text-muted);
  min-width: 2.6rem;
  text-align: right;
}

.detalhe-tarefas {
  margin: 0;
  font-size: 0.85rem;
}

.estado-vazio {
  text-align: center;
  padding: 3rem 1.5rem;
}

.estado-vazio p {
  margin: 0 0 0.35rem;
}
</style>
