import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Crea una nueva feature en el backlog.json. Calcula automáticamente el siguiente ID y genera la ruta del archivo de contexto.",
  args: {
    name: tool.schema.string().describe("Nombre técnico en snake_case (ej: 'user_auth', 'data_export')"),
    title: tool.schema.string().describe("Título descriptivo de la funcionalidad"),
    description: tool.schema.string().describe("Explicación detallada de qué debe hacer la feature"),
    acceptance: tool.schema.array(tool.schema.string()).describe("Lista de criterios de aceptación que deben cumplirse"),
  },
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/add_feature.py")
    const backlogPath = path.join(context.worktree, "backlog.json")
    
    // Convertimos el array de acceptance a un string separado por | para el script de Python
    const acceptanceStr = args.acceptance.join("|")
    
    try {
      const result = await Bun.$`python3 ${scriptPath} --name ${args.name} --title ${args.title} --description ${args.description} --acceptance ${acceptanceStr} --file ${backlogPath}`.text()
      return result.trim()
    } catch (error) {
      return `Error al crear la feature: ${error instanceof Error ? error.message : String(error)}`
    }
  },
})
