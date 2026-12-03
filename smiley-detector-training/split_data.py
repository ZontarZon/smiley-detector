import python_splitter
# This splits the data into train/test/val.
# Delete the Train_Test_Folder before running this.
#@ source: https://medium.com/@bharatadk.on/how-to-split-folder-of-images-into-train-test-validation-with-shuffling-randomly-in-machine-b0703b0ffba7
python_splitter.split_from_folder("./data", train = 0.6, test = 0.1, val = 0.3)