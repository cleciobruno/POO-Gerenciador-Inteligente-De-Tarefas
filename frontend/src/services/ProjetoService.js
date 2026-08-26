import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export class ProjetoService {
  constructor() {
    this.http = axios.create({ baseURL: API_URL });
  }

  async listar(usuarioId) {
    const { data } = await this.http.get("/projetos", { params: { usuario_id: usuarioId } });
    return data;
  }

  async criar(nome, usuarioId) {
    const { data } = await this.http.post("/projetos", { nome, usuario_id: usuarioId });
    return data;
  }

  async remover(projetoId) {
    await this.http.delete(`/projetos/${projetoId}`);
  }
}

export default new ProjetoService();
