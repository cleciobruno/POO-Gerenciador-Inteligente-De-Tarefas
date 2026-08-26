<script setup>
import { onMounted, ref } from "vue";

import NavBar from "../components/NavBar.vue";
import relatorioService from "../services/RelatorioService";

const LABELS_PRIORIDADE = { baixa: "Baixa", media: "Media", alta: "Alta", urgente: "Urgente" };
const CLASSE_PRIORIDADE = { baixa: "badge-cinza", media: "badge-azul", alta: "badge-laranja", urgente: "badge-vermelho" };

const relatorio = ref(null);
const carregando = ref(true);

async function carregar() {
  carregando.value = true;
  relatorio.value = await relatorioService.gerar();
  carregando.value = false;
}

onMounted(carregar);
</script>

<template>
  <div>
    <NavBar />

    <main class="page">
      <h1>Relatorio Geral</h1>
      <p class="texto-apagado subtitulo">Visao consolidada de todos os projetos e usuarios</p>

      <p v-if="carregando" class="texto-apagado">Carregando...</p>

      <div v-else-if="relatorio" class="secoes">
        <section class="card">
          <h2>Tarefas pendentes por prioridade</h2>
          <div class="grade-prioridades">
            <div
              v-for="(total, prioridade) in relatorio.tarefas_pendentes_por_prioridade"
              :key="prioridade"
              class="stat-prioridade"
            >
              <span class="badge" :class="CLASSE_PRIORIDADE[prioridade]">
                {{ LABELS_PRIORIDADE[prioridade] || prioridade }}
              </span>
              <strong>{{ total }}</strong>
            </div>
          </div>
        </section>

        <section class="card">
          <h2>Projetos por percentual de conclusao</h2>
          <p v-if="!relatorio.projetos_por_percentual_conclusao.length" class="texto-apagado">
            Nenhum projeto cadastrado.
          </p>
          <div v-else class="lista-ranking">
            <div
              v-for="(item, indice) in relatorio.projetos_por_percentual_conclusao"
              :key="item.projeto_id"
              class="linha-ranking"
            >
              <span class="posicao">{{ indice + 1 }}</span>
              <div class="ranking-info">
                <div class="ranking-topo">
                  <strong>{{ item.nome }}</strong>
                  <span class="texto-apagado">{{ item.tarefas_concluidas }}/{{ item.total_tarefas }} tarefas</span>
                </div>
                <div class="barra">
                  <div class="preenchida" :style="{ width: `${item.percentual_conclusao}%` }"></div>
                </div>
              </div>
              <span class="percentual">{{ item.percentual_conclusao }}%</span>
            </div>
          </div>
        </section>

        <section class="card">
          <h2>Tarefas concluidas por usuario</h2>
          <p v-if="!relatorio.tarefas_concluidas_por_usuario.length" class="texto-apagado">
            Nenhum usuario cadastrado.
          </p>
          <table v-else>
            <thead>
              <tr>
                <th>Usuario</th>
                <th>Total Concluidas</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in relatorio.tarefas_concluidas_por_usuario" :key="item.usuario_id">
                <td>{{ item.nome }}</td>
                <td>{{ item.total_concluidas }}</td>
              </tr>
            </tbody>
          </table>
        </section>
      </div>
    </main>
  </div>
</template>

<style scoped>
.page h1 {
  font-size: 1.6rem;
  margin: 0 0 0.25rem;
}

.subtitulo {
  margin: 0 0 1.5rem;
}

.secoes {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.card h2 {
  font-size: 1.05rem;
  margin: 0 0 1rem;
}

.grade-prioridades {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 0.75rem;
}

.stat-prioridade {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  align-items: flex-start;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: 0.85rem;
}

.stat-prioridade strong {
  font-size: 1.5rem;
}

.lista-ranking {
  display: flex;
  flex-direction: column;
  gap: 0.9rem;
}

.linha-ranking {
  display: flex;
  align-items: center;
  gap: 0.9rem;
}

.posicao {
  width: 1.6rem;
  height: 1.6rem;
  border-radius: 50%;
  background: var(--color-primary-soft);
  color: var(--color-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.8rem;
  font-weight: 700;
  flex-shrink: 0;
}

.ranking-info {
  flex: 1;
  min-width: 0;
}

.ranking-topo {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 0.5rem;
  margin-bottom: 0.35rem;
}

.ranking-topo strong {
  font-size: 0.95rem;
}

.ranking-topo span {
  font-size: 0.8rem;
  white-space: nowrap;
}

.barra {
  height: 6px;
  background: #eef0f5;
  border-radius: 999px;
  overflow: hidden;
}

.preenchida {
  height: 100%;
  background: var(--color-primary);
  border-radius: 999px;
}

.percentual {
  font-weight: 700;
  font-size: 0.9rem;
  min-width: 3rem;
  text-align: right;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  border-bottom: 1px solid var(--color-border);
  padding: 0.6rem 0.4rem;
  text-align: left;
  font-size: 0.9rem;
}

th {
  color: var(--color-text-muted);
  font-weight: 600;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
</style>
