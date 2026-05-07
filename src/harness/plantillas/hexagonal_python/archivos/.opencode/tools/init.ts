import { tool } from "@opencode-ai/plugin"
import path from "path"

export default tool({
  description: "Verifica e inicializa el entorno de desarrollo. Asegura que Python esté instalado y que todos los archivos críticos del repositorio estén en su lugar.",
  args: {}, // No requiere argumentos
  async execute(args, context) {
    const scriptPath = path.join(context.worktree, "scripts/init.sh")
    
    try {
      // Ejecutamos el script de bash
      const result = await Bun.$`bash ${scriptPath}`.text()
      return result.trim()
    } catch (error) {
      return `Error de inicialización: ${error instanceof Error ? error.message : String(error)}`
    }
  },
})
