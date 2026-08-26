import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export class TarefaService {
  constructor() {
    this.http = axios.create({ baseURL: API_URL });
  }

  async listar(projetoId) {
    const { data } = await this.http.get(`/projetos/${projetoId}/tarefas`);
    return data;
  }

  async criar(projetoId, tarefa) {
    const { data } = await this.http.post(`/projetos/${projetoId}/tarefas`, tarefa);
    return data;
  }

  async atualizarStatus(tarefaId, status) {
    const { data } = await this.http.patch(`/tarefas/${tarefaId}/status`, { status });
    return data;
  }

  async remover(tarefaId) {
    await this.http.delete(`/tarefas/${tarefaId}`);
  }
}

export default new TarefaService();
