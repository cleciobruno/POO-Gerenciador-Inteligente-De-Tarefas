import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export class RelatorioService {
  constructor() {
    this.http = axios.create({ baseURL: API_URL });
  }

  async gerar() {
    const { data } = await this.http.get("/relatorios");
    return data;
  }
}

export default new RelatorioService();
