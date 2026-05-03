import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Lista todas las features que tienen el estado 'pending' en el backlog.json. Úsala para saber qué tareas están disponibles para empezar.",
  args: {}, // No requiere argumentos
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/get_pending.py")
    const backlogPath = path.join(context.worktree, "backlog.json")
    
    try {
      const result = await Bun.$`python3 ${scriptPath} --file ${backlogPath}`.text()
      return result.trim()
    } catch (error) {
      return `Error al consultar tareas pendientes: ${error instanceof Error ? error.message : String(error)}`
    }
  },
})
