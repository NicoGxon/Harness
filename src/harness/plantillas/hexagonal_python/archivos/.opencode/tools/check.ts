import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Valida la integridad del proyecto. Ejecuta pruebas de sintaxis Python, valida el formato del backlog y corre los tests automáticos. DEBE ejecutarse antes de marcar cualquier tarea como finalizada.",
  args: {}, // No requiere argumentos
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/check.sh")
    
    try {
      // Ejecutamos el script de validación
      const result = await Bun.$`bash ${scriptPath}`.text()
      return result.trim()
    } catch (error) {
      // Si el script falla (exit code != 0), Bun.$ lanza un error.
      // Capturamos el error para devolver el mensaje descriptivo.
      return `Fallo de Integridad:\n${error instanceof Error ? error.message : String(error)}`
    }
  },
})
