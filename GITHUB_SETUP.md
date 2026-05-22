# Guía de Subida a GitHub

Esta guía te ayuda a subir tu primer repositorio a GitHub de forma correcta y profesional.

## ✅ Checklist Pre-GitHub

Antes de subir, verifica que:

- [ ] `.env` NO está en el repositorio (está en `.gitignore`)
- [ ] `output/` NO está en el repositorio (está en `.gitignore`)
- [ ] `venv/` está ignorado
- [ ] `__pycache__/` está ignorado
- [ ] `requirements.txt` tiene todas las dependencias
- [ ] `README.md` se ve bien
- [ ] `CHANGELOG.md` documenta los cambios
- [ ] `LICENSE` está presente
- [ ] Documentación está en `docs/`
- [ ] No hay archivos sensibles (.env, tokens, etc)

## 🚀 Paso a Paso

### 1. Crear Repositorio en GitHub

1. Ve a [github.com/new](https://github.com/new)
2. **Repository name**: `shadowcollector`
3. **Description**: `Advanced Browser Credentials Extraction - Educational Project`
4. **Visibility**: Public
5. **Initialize**: NO - no marques "Add a README file", "Add .gitignore", "Choose a license"
6. Click "Create repository"

### 2. Configurar Git Localmente

Abre PowerShell o Command Prompt en la carpeta del proyecto:

```bash
# Inicializar repositorio
git init

# Añadir todos los archivos
git add .

# Primer commit
git commit -m "Initial commit: Phase 1 - Advanced browser credentials extraction

- DPAPI + AES-256-GCM decryption
- Chrome, Edge, Brave and more
- Cookie theft and password recovery
- Comprehensive documentation"

# Renombrar rama a main (GitHub usa main por defecto)
git branch -M main

# Añadir repositorio remoto
git remote add origin https://github.com/TU_USERNAME/shadowcollector.git

# Subir a GitHub
git push -u origin main
```

### 3. Reemplazar Valores

En los comandos de arriba:
- Reemplaza `TU_USERNAME` con tu nombre de usuario de GitHub
- Ej: `https://github.com/john_doe/shadowcollector.git`

## 📝 Guía Rápida de Comandos

### Si necesitas actualizar el repositorio después:

```bash
# Ver estado
git status

# Añadir cambios
git add .

# Hacer commit
git commit -m "Descripción del cambio"

# Subir a GitHub
git push
```

### Si necesitas hacer cambios antes del primer push:

```bash
# Ver cambios sin staged
git diff

# Ver cambios con staged
git diff --staged

# Si tienes cambios, reinicia el último commit (antes de push)
git reset --soft HEAD~1

# Luego haz los cambios y vuelve a hacer commit
```

## 🔍 Verificación Post-Push

Después de hacer push, verifica en GitHub:

1. **Visita** `https://github.com/tu_username/shadowcollector`
2. Verifica que aparecen todos los archivos
3. El README.md se muestra correctamente
4. La descripción es clara
5. Los badges están visibles

## ⚙️ Configuración Adicional en GitHub (Opcional)

### Topics (Tags)
Añade estos temas para que te encuentren:
- `information-stealer`
- `malware-analysis`
- `education`
- `security`
- `python`
- `credentials`

En repositorio > About > Add topics

### Description
Edita la descripción:
`Advanced Browser Credentials Extraction - Educational Security Project`

### Add .gitattributes (Avanzado)

Para asegurar consistencia en saltos de línea:

```
*.py text eol=lf
*.md text eol=lf
*.txt text eol=lf
```

Guárdalo en raíz como `.gitattributes`

## 📊 Estructura Visible en GitHub

Tu repositorio se verá así:

```
shadowcollector
├─ README.md (se mostrará automáticamente)
├─ CHANGELOG.md
├─ LICENSE (MIT)
├─ requirements.txt
├─ .gitignore
├─ modules/
├─ docs/
└─ (otros archivos)
```

## 🚨 Errores Comunes

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/tu_username/shadowcollector.git
```

### Error: "fatal: not a git repository"
```bash
git init
```

### No se suben archivos
Verifica `.gitignore`:
```bash
# Ver qué se ignora
git check-ignore -v *

# Si algo está mal, edita .gitignore
```

### Archivo `.env` se sube accidentalmente
```bash
# Remover del historio
git rm --cached .env
git commit -m "Remove .env (sensitive data)"
git push
```

## 💡 Consejos Profesionales

1. **Commit Messages**: Sé descriptivo
   - ❌ "fix"
   - ✅ "Fix DPAPI decryption for v20 encrypted cookies"

2. **Tags para Releases**: Después de push
   ```bash
   git tag -a v1.0.0 -m "Phase 1 Release"
   git push origin v1.0.0
   ```

3. **Branch Protection**: En Settings > Branches
   - Requiere review para pull requests
   - Bloquea cambios directos a main

4. **Secrets**: Para Telegram Bot Token
   - NO hardcodees en el código
   - Usa `.env` que está en `.gitignore`

## 🎯 Próximas Mejoras

Después de subir v1.0.0:

- [ ] Crear rama `develop` para trabajo futuro
- [ ] Escribir primeras GitHub Actions (CI/CD)
- [ ] Agregar Tests
- [ ] Crear Issues template
- [ ] Crear Pull Request template

## 📚 Recursos

- [GitHub Quickstart](https://docs.github.com/en/get-started/quickstart)
- [Git Guide](https://git-scm.com/docs)
- [Conventional Commits](https://www.conventionalcommits.org/)

## ✨ ¡Listo!

Una vez que hagas push, tu proyecto estará visible públicamente en GitHub.

Otros desarrolladores podrán:
- Ver tu código
- Clonar el repositorio
- Reportar issues
- Colaborar (si lo permites)

¡Felicidades por tu primer repositorio público! 🎉

---

**Nota**: Asegúrate de que `.env` NUNCA se suba a GitHub (debe estar en `.gitignore`)
