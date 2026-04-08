    transforms.RandomRotation(20),
    transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.1, hue=0.1),


    transforms.RandomAffine(degrees=0, translate=(0.1, 0.1), scale=(0.9, 1.1), shear=10),
    transforms.RandomHorizontalFlip(),




    #  Augmentation القوية
    transforms.RandomRotation(15), # زيادة الدوران إلى 15 درجة
    transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.1, hue=0.1), # زيادة تغيير الألوان

    # إضافة تحويلات حاسمة:
    transforms.RandomAffine(degrees=0, translate=(0.1, 0.1), scale=(0.9, 1.1), shear=10), # تحريك وتكبير/تصغير عشوائي
    transforms.RandomHorizontalFlip(), # قلب الصورة أفقياً



