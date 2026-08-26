import axios from "axios";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export class UsuarioService {
  constructor() {
    this.http = axios.create({ baseURL: API_URL });
  }

  async listar() {
    const { data } = await this.http.get("/usuarios");
    return data;
  }

  async cadastrar(usuario) {
    const { data } = await this.http.post("/usuarios", usuario);
    return data;
  }

  async login(credenciais) {
    const { data } = await this.http.post("/usuarios/login", credenciais);
    return data;
  }
}

export default new UsuarioService();
