import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Actualiza el estado de una feature en el backlog.json. Utilízalo para marcar tareas como 'in_progress', 'review' o 'done'.",
  args: {
    id: tool.schema.string().describe("El ID de la feature a actualizar (ej: '1', '2')"),
    status: tool.schema.enum(["pending", "in_progress", "review", "done"]).describe("El nuevo estado de la feature"),
  },
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/update_backlog.py")
    const backlogPath = path.join(context.worktree, "backlog.json")
    
    try {
      // Ejecutamos el script de actualización
      const result = await Bun.$`python3 ${scriptPath} --id ${args.id} --status ${args.status} --file ${backlogPath}`.text()
      return result.trim()
    } catch (error) {
      return `Error al actualizar el backlog: ${error instanceof Error ? error.message : String(error)}`
    }
  },
})
