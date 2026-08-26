<script setup>
import { onMounted, reactive, ref } from "vue";
import { useRoute } from "vue-router";

import NavBar from "../components/NavBar.vue";
import tarefaService from "../services/TarefaService";

const PRIORIDADES = ["baixa", "media", "alta", "urgente"];
const STATUS = ["pendente", "em_andamento", "concluida"];

const LABELS_PRIORIDADE = { baixa: "Baixa", media: "Media", alta: "Alta", urgente: "Urgente" };
const LABELS_STATUS = { pendente: "Pendente", em_andamento: "Em andamento", concluida: "Concluida" };
const CLASSE_PRIORIDADE = { baixa: "badge-cinza", media: "badge-azul", alta: "badge-laranja", urgente: "badge-vermelho" };

const route = useRoute();
const projetoId = Number(route.params.id);

const tarefas = ref([]);
const erro = ref("");
const carregando = ref(true);

const novaTarefa = reactive({
  titulo: "",
  descricao: "",
  prioridade: "media",
  data_limite: "",
});

async function carregar() {
  carregando.value = true;
  tarefas.value = await tarefaService.listar(projetoId);
  carregando.value = false;
}

async function criarTarefa() {
  erro.value = "";
  try {
    await tarefaService.criar(projetoId, { ...novaTarefa });
    novaTarefa.titulo = "";
    novaTarefa.descricao = "";
    novaTarefa.prioridade = "media";
    novaTarefa.data_limite = "";
    await carregar();
  } catch (e) {
    erro.value = e.response?.data?.detail || "Erro ao criar tarefa";
  }
}

async function mudarStatus(tarefa, status) {
  await tarefaService.atualizarStatus(tarefa.id, status);
  await carregar();
}

async function removerTarefa(tarefaId) {
  await tarefaService.remover(tarefaId);
  await carregar();
}

onMounted(carregar);
</script>

<template>
  <div>
    <NavBar />

    <main class="page">
      <router-link :to="{ name: 'home' }" class="link-voltar">&larr; Voltar para projetos</router-link>
      <h1>Tarefas</h1>

      <form class="card formulario-tarefa" @submit.prevent="criarTarefa">
        <div>
          <label class="label">Titulo</label>
          <input v-model="novaTarefa.titulo" class="input" type="text" placeholder="O que precisa ser feito?" required />
        </div>

        <div>
          <label class="label">Descricao</label>
          <textarea v-model="novaTarefa.descricao" class="input" placeholder="Detalhes da tarefa (opcional)"></textarea>
        </div>

        <div class="linha">
          <div>
            <label class="label">Prioridade</label>
            <select v-model="novaTarefa.prioridade" class="input">
              <option v-for="p in PRIORIDADES" :key="p" :value="p">{{ LABELS_PRIORIDADE[p] }}</option>
            </select>
          </div>

          <div>
            <label class="label">Data limite</label>
            <input v-model="novaTarefa.data_limite" class="input" type="date" required />
          </div>
        </div>

        <p v-if="erro" class="mensagem-erro">{{ erro }}</p>

        <button class="btn btn-primary" type="submit">+ Adicionar Tarefa</button>
      </form>

      <p v-if="carregando" class="texto-apagado">Carregando...</p>

      <div v-else-if="tarefas.length" class="lista-tarefas">
        <div v-for="tarefa in tarefas" :key="tarefa.id" class="card tarefa-card">
          <div class="tarefa-corpo">
            <div class="tarefa-cabecalho">
              <h3>{{ tarefa.titulo }}</h3>
              <span class="badge" :class="CLASSE_PRIORIDADE[tarefa.prioridade]">
                {{ LABELS_PRIORIDADE[tarefa.prioridade] }}
              </span>
            </div>
            <p v-if="tarefa.descricao" class="texto-apagado descricao-tarefa">{{ tarefa.descricao }}</p>
            <p class="texto-apagado data-limite">Prazo: {{ tarefa.data_limite }}</p>
          </div>

          <div class="tarefa-acoes">
            <select
              class="input select-status"
              :class="`select-${tarefa.status}`"
              :value="tarefa.status"
              @change="mudarStatus(tarefa, $event.target.value)"
            >
              <option v-for="s in STATUS" :key="s" :value="s">{{ LABELS_STATUS[s] }}</option>
            </select>
            <button class="btn btn-danger" @click="removerTarefa(tarefa.id)">Remover</button>
          </div>
        </div>
      </div>

      <div v-else class="card estado-vazio">
        <p>Nenhuma tarefa cadastrada ainda.</p>
        <p class="texto-apagado">Adicione a primeira tarefa usando o formulario acima.</p>
      </div>
    </main>
  </div>
</template>

<style scoped>
.link-voltar {
  display: inline-block;
  font-size: 0.85rem;
  color: var(--color-text-muted);
  margin-bottom: 0.75rem;
}

.page h1 {
  font-size: 1.6rem;
  margin: 0 0 1.5rem;
}

.formulario-tarefa {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.linha {
  display: flex;
  gap: 1rem;
}

.linha > div {
  flex: 1;
}

.formulario-tarefa .btn {
  align-self: flex-start;
}

.lista-tarefas {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.tarefa-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

.tarefa-corpo {
  flex: 1;
  min-width: 200px;
}

.tarefa-cabecalho {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  flex-wrap: wrap;
}

.tarefa-cabecalho h3 {
  margin: 0;
  font-size: 1rem;
}

.descricao-tarefa {
  margin: 0.35rem 0 0;
  font-size: 0.9rem;
}

.data-limite {
  margin: 0.35rem 0 0;
  font-size: 0.8rem;
}

.tarefa-acoes {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  flex-wrap: wrap;
}

.select-status {
  width: auto;
  padding: 0.4rem 0.6rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-width: 1px;
}

.select-pendente {
  color: #475569;
  border-color: #cbd5e1;
  background: #f8fafc;
}

.select-em_andamento {
  color: #1d4ed8;
  border-color: #bfdbfe;
  background: #eff6ff;
}

.select-concluida {
  color: var(--color-success);
  border-color: #bbf7d0;
  background: var(--color-success-soft);
}

.estado-vazio {
  text-align: center;
  padding: 3rem 1.5rem;
}

.estado-vazio p {
  margin: 0 0 0.35rem;
}
</style>
