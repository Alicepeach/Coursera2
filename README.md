# CI/CD Final Project

Proyecto de muestra para practicar CI/CD con GitHub Actions, Tekton y OpenShift. La aplicación expone un endpoint HTTP sencillo y se valida con Flake8 y nose2.

## Contenido

- `.github/workflows/workflow.yml`: lint y pruebas unitarias en cada push y pull request.
- `.tekton/tasks.yml`: tareas Tekton de limpieza, clonación, lint, pruebas, construcción de imagen y despliegue.
- `.tekton/pipeline.yml`: conecta las tareas para ejecutar el flujo CI/CD.
- `.tekton/pipelinerun.yml`: ejemplo de ejecución parametrizado para adaptar al clúster.
- `app.py`, `tests/`, `requirements.txt`: aplicación y pruebas.

## Ejecutar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flake8 app.py tests
nose2 -v
python app.py
```

La aplicación escucha en el puerto `8000`; comprueba `http://localhost:8000/health`.

## Configurar GitHub Actions

Sube el repositorio a GitHub. El workflow se ejecuta automáticamente en `push` y `pull_request`. En GitHub, abre **Actions**, selecciona **CI**, y conserva la ejecución exitosa como evidencia. La URL que solicita la tarea tendrá este formato:

`https://github.com/<usuario>/<repositorio>/blob/<rama>/.github/workflows/workflow.yml`

La URL del README tendrá este formato:

`https://github.com/<usuario>/<repositorio>/blob/<rama>/README.md`

## Desplegar en OpenShift con Tekton

Requisitos: OpenShift Pipelines instalado, `oc` autenticado, permiso para crear `Task`, `Pipeline`, `PipelineRun`, `PersistentVolumeClaim`, `Deployment` y `Service`, y acceso al registry integrado.

1. Ajusta `.tekton/pipelinerun.yml`: `repo-url`, `revision`, `image-reference` y el nombre/namespace de la PVC.
2. Crea la PVC desde `.tekton/pvc.yml` y espera que quede `Bound`.
3. Aplica las tareas y pipeline, y después inicia la ejecución:

```bash
oc apply -f .tekton/pvc.yml
oc apply -f .tekton/tasks.yml
oc apply -f .tekton/pipeline.yml
oc apply -f .tekton/pipelinerun.yml
oc get pipelineruns
tkn pipelinerun logs oc-final -f -n "$(oc project -q)"
```

El `image-reference` debe apuntar a un repositorio de imágenes al que el clúster pueda hacer push y que OpenShift pueda leer, por ejemplo el registry integrado del proyecto. Configura las credenciales de registry en el ServiceAccount utilizado por Tekton si tu clúster las requiere. No guardes contraseñas ni tokens en Git.

Los manifiestos usan `git-clone` mediante `git` y `buildah`; si las políticas de tu clúster prohíben estas imágenes o la estrategia de build, reemplaza las imágenes por las aprobadas por tu administrador.

## Enlaces para entregar

Reemplaza los marcadores por el propietario, repositorio y rama reales después de subir los archivos:

1. README: `https://github.com/<usuario>/<repositorio>/blob/<rama>/README.md`
2. GitHub Actions: `https://github.com/<usuario>/<repositorio>/blob/<rama>/.github/workflows/workflow.yml`
3. Tareas Tekton: `https://github.com/<usuario>/<repositorio>/blob/<rama>/.tekton/tasks.yml`

## Evidencia que debes capturar en tu entorno

Guarda las capturas con estos nombres exactos antes de entregar:

- `oc-pipelines-console-pvc-details.png`: detalles de la PVC en la consola OpenShift, con estado `Bound`.
- `oc-pipelines-oc-final.png`: detalles del Pipeline `oc-final` en la consola OpenShift.
- `oc-pipelines-oc-green.png`: ejecución de `oc-final` completada con estado exitoso.

Para la salida de GitHub Actions, abre la ejecución exitosa y copia el log completo de los pasos `Lint (Flake8)` y `Unit tests (nose2)`, junto con el estado exitoso de los demás pasos. Para los registros de la aplicación, usa `oc logs deployment/openshift-ci-cd-sample` y copia la salida real. La app registra `SERVICERUNNING` y el puerto `8000` al arrancar. No se incluyen capturas ni logs simulados en este repositorio.
