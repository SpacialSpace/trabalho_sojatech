Arquivo .zip contém o script python e também as fotos usadas no paper disponível em https://www.overleaf.com/project/6b060898148eafb22b50fffa/share#c132e148a58d7b204ee5dd9e45c95567034c7007d69fde63.

Fotos do dataset PlantVillage Dataset, disponível em https://www.kaggle.com/datasets/emmarex/plantdisease (Exclusivamente Pepper_bell_healthy e Pepper_bell_Bacterial_spot)

Passo a passo do uso:

1. Entrar no GCS (Google Cloud Shell), seja diretamente ou por laboratórios do Google Skill Labs (e.g https://www.skills.google/course_templates/633/labs/609032)
2. Dar upload do SojaTech.zip
3. Executar: unzip SojaTech.zip
             pip install google-cloud-vision
             gcloud auth application-default login
             gcloud auth application-default set-quota-project $(gcloud config get-value project)
             python3 analise_folhas.py
