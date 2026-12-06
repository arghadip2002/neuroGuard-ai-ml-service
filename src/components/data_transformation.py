
# from torchvision import transforms
# from torch.utils.data import DataLoader

# from src.dataset.classification_dataset import ClassificationDataset


# class DataTransformation:

#     def __init__(self, config):

#         self.config = config

#     def get_transforms(self):

#         classification_transform = transforms.Compose([

#             transforms.Resize((
#                 self.config.image_size,
#                 self.config.image_size
#             )),

#             transforms.ToTensor(),

#             transforms.Normalize(
#                 mean=[0.485, 0.456, 0.406],
#                 std=[0.229, 0.224, 0.225]
#             )
#         ])

#         return classification_transform

#     def initiate_data_transformation(self, split_dirs):

#         transform = self.get_transforms()

#         # Create datasets
#         train_dataset = ClassificationDataset(
#             root_dir=split_dirs["train"],
#             transform=transform,
#             class_to_idx=self.config.class_to_idx
#         )

#         val_dataset = ClassificationDataset(
#             root_dir=split_dirs["validation"],
#             transform=transform,
#             class_to_idx=self.config.class_to_idx
#         )

#         test_dataset = ClassificationDataset(
#             root_dir=split_dirs["test"],
#             transform=transform,
#             class_to_idx=self.config.class_to_idx
#         )

#         # Create DataLoaders
#         train_loader = DataLoader(
#             train_dataset,
#             batch_size=self.config.batch_size,
#             shuffle=True,
#             num_workers=self.config.num_workers
#         )

#         val_loader = DataLoader(
#             val_dataset,
#             batch_size=self.config.batch_size,
#             shuffle=False,
#             num_workers=self.config.num_workers
#         )

#         test_loader = DataLoader(
#             test_dataset,
#             batch_size=self.config.batch_size,
#             shuffle=False,
#             num_workers=self.config.num_workers
#         )

#         return {
#             "train": train_loader,
#             "validation": val_loader,
#             "test": test_loader
#         }
