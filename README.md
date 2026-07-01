**Face Recognition with Transfer Learning**

this project is for the Deep Learning project work and the goal is to build a NN that recognizes my face and distinguishes it from other faces and objects. 

It uses Transfer Learning with a CNN achitecture other than VGG, which is a requierment for the project. 

Classes: 
my_face / unkonwn_face / objects

for the dataset, it is a self-created dataset and contains private face images. that is why the dataset is not ncluded in the repo. Gnerally the dataset is organized into: 

data/raw/my_face/
data/raw/unkown_face/
data/raw/objects/

After preprocessing and splitting, the images are stored in: 

data/processed/train/
data/processed/validation/
data/processed/test/ 

**Method**

As mention, the aim of the project to use transfer learning. A pretrained CNN is used as a feature extractor and a custom classification head is added for the target classes

The work flow: 

1. create and orginze dataset
2. preprocess the images
3. split dataset into training, validation and test sets
4. build a transfer learning model
5. train the model 
6. evaluation 
7. analyze correct and incorrect predictions


