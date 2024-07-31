# HoneyHunt Standalone

Description
---
Files for the final requirement for CS 242.

Visualization Steps
---
- Topic Modeling: Included in folder submission. Set lambda to 0.3-0.4.
  - `cs242_normal_websites_gensim_model.html` 
  - `cs242_phishing_websites_gensim_model.html`
- URL Structure: `B_CS242_TopicModeling.ipynb`
- Sunburst Diagram:
  - Normal Domains/Subdomains: https://public.flourish.studio/visualisation/18060838/
  - Phish Domains/Subdomains: https://public.flourish.studio/visualisation/18060048/
- Embedding Projector
  1. Go to https://projector.tensorflow.org/
  2. On the left side of the panel, click 'Load'
     - TSV File of Vectors: `data/embedding_projector/mini_cluster.tsv`
     - TSV File of Metadata: `data/embedding_projector/metadata.txt`
  3. The default visualization is in PCA. Switch to t-SNE.
  4. On the left hand side, configure the parameters:
     - Perplexity: 50-60
     - Learning Rate: 10
     - Supervise: 50-60
     - Color by: label
  5. To see the spread out cluster, the 'Perturb' button can be used.
![embed_proj.PNG](img%2Fembed_proj.PNG)

Folders/Files
---
- `A_CS242_Preprocess_Data.ipynb` - Data preprocessing
- `B_CS242_TopicModeling.ipynb` - Visualize webpages
- `C_CS242_Visualization_URL.ipynb` - Visualize URL structure
- `whois_extractor.py` - whois extraction script, with multiprocessing
- `cs242_normal_websites_gensim_model.html` - Resulting visualization from `B_CS242_TopicModeling.ipynb` 
- `cs242_phishing_websites_gensim_model.html` - Resulting visualization from `B_CS242_TopicModeling.ipynb` 

- `data/` - contains the input and preprocessed files.
  - `datase_*.gzip` - data used in `C_CS242_Visualization_URL.ipynb`
  - `topic_modeling/` - contains resulting files from `B_CS242_TopicModeling.ipynb`
  - [242_df_wfeat.pkl](https://drive.google.com/file/d/1YMB8CSB56Qp_mGmCwjzamfPmoC4Rg7-6/view?usp=drive_link) - In Google drive, raw data
    - used in `A_CS242_Preprocess_Data.ipynb`
- 
- `gen_models/` - contains the clustering model
- `results/` - where `[output_path]` will be stored

