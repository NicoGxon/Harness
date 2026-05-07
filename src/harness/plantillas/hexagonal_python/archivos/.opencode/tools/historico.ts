import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Guarda un registro en el historial de actividades del proyecto. Utiliza esta herramienta cada vez que completes un hito o cambies el estado de una tarea.",
  args: {
    id: tool.schema.string().describe("ID numérico de la feature o tarea (ej: '01', '02')"),
    tarea: tool.schema.string().describe("Nombre o descripción corta de la tarea"),
    detalle: tool.schema.string().describe("Descripción clara de lo realizado"),
    archivo: tool.schema.string().describe("Archivo principal afectado"),
    estado: tool.schema.string().describe("Estado final (ej: 'completado', 'error', 'en progreso')"),
  },
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/script_historico.py")
    
    // El agente se sigue obteniendo del contexto para que sea automático
    const agente = context.agent || "default"
    
    try {
      // Usamos el id que nos pasa el agente (el de la feature)
      const result = await Bun.$`python3 ${scriptPath} --id ${args.id} --tarea ${args.tarea} --agente ${agente} --detalle ${args.detalle} --archivo ${args.archivo} --estado ${args.estado}`.text()
      return result.trim() || "Registro guardado exitosamente."
    } catch (error) {
      return `Error al guardar en el historial: ${error instanceof Error ? error.message : String(error)}`
    }
  },
})
