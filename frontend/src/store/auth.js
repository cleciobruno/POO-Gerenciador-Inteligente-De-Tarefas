import { reactive } from "vue";

export const authStore = reactive({
  usuario: null,

  definirUsuario(usuario) {
    this.usuario = usuario;
  },

  logout() {
    this.usuario = null;
  },
});
