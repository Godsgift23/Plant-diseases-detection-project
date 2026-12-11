# Tomato Leaf Disease Detection

A CNN that classifies tomato leaf photos into 9 diseases or healthy.

**Live app:** https://plant-diseases-detection-project-vkxxrw5xg7modmegc4hfpz.streamlit.app/

## Data
PlantVillage (tomato images): https://github.com/spMohanty/PlantVillage-Dataset

## Procedure
1. Split: 70% training, 15% validation, 15% test.
2. Preprocessing: resized to 128x128, pixels scaled to 0-1.
3. Augmentation: random flips and rotations.
4. Model: 4 convolution blocks, pooling, dropout, softmax output.
5. Experiments: three dropout and learning rate settings, best chosen on validation accuracy.
6. Final training: up to 25 epochs with early stopping.

## Test results (2,724 images)
Accuracy 0.81, macro precision 0.79, macro recall 0.76, macro F1 0.74.
See the reports folder for details.

## Limitations
Some of the misclassified leaves were spotted, some shrunken and some brown.
Different diseases can share these signs, which may explain some confusion.
Only 50% of Late Blight and 48% of Leaf Mold cases were caught, and 92
diseased leaves were labelled healthy. Photos had plain backgrounds, so
farm photos may give worse results.
