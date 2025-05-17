C:\Users\Dell\miniconda3\envs\wheat-leaf-disease\python.exe F:\Code\Nitin\AI\wheat-leaf-disease\main_93.py 
2025-05-17 21:08:25.771391: I tensorflow/core/util/port.cc:153] oneDNN custom operations are on. You may see slightly different numerical results due to floating-point round-off errors from different computation orders. To turn them off, set the environment variable `TF_ENABLE_ONEDNN_OPTS=0`.
2025-05-17 21:08:27.481716: I tensorflow/core/util/port.cc:153] oneDNN custom operations are on. You may see slightly different numerical results due to floating-point round-off errors from different computation orders. To turn them off, set the environment variable `TF_ENABLE_ONEDNN_OPTS=0`.
Found 3687 files belonging to 4 classes.
2025-05-17 21:08:31.229166: I tensorflow/core/platform/cpu_feature_guard.cc:210] This TensorFlow binary is optimized to use available CPU instructions in performance-critical operations.
To enable the following instructions: SSE3 SSE4.1 SSE4.2 AVX AVX2 AVX512F AVX512_VNNI FMA, in other operations, rebuild TensorFlow with the appropriate compiler flags.
C:\Users\Dell\miniconda3\envs\wheat-leaf-disease\lib\site-packages\keras\src\layers\convolutional\base_conv.py:107: UserWarning: Do not pass an `input_shape`/`input_dim` argument to a layer. When using Sequential models, prefer using an `Input(shape)` object as the first layer in the model instead.
  super().__init__(activity_regularizer=activity_regularizer, **kwargs)
Found 1112 files belonging to 4 classes.
Model: "sequential"
┌─────────────────────────────────┬────────────────────────┬───────────────┐
│ Layer (type)                    │ Output Shape           │       Param # │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d (Conv2D)                 │ (None, 128, 128, 32)   │           896 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_1 (Conv2D)               │ (None, 126, 126, 32)   │         9,248 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ batch_normalization             │ (None, 126, 126, 32)   │           128 │
│ (BatchNormalization)            │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ max_pooling2d (MaxPooling2D)    │ (None, 63, 63, 32)     │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_2 (Conv2D)               │ (None, 63, 63, 64)     │        18,496 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_3 (Conv2D)               │ (None, 61, 61, 64)     │        36,928 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ batch_normalization_1           │ (None, 61, 61, 64)     │           256 │
│ (BatchNormalization)            │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ max_pooling2d_1 (MaxPooling2D)  │ (None, 30, 30, 64)     │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_4 (Conv2D)               │ (None, 30, 30, 128)    │        73,856 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_5 (Conv2D)               │ (None, 28, 28, 128)    │       147,584 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ batch_normalization_2           │ (None, 28, 28, 128)    │           512 │
│ (BatchNormalization)            │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ max_pooling2d_2 (MaxPooling2D)  │ (None, 14, 14, 128)    │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_6 (Conv2D)               │ (None, 14, 14, 256)    │       295,168 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ conv2d_7 (Conv2D)               │ (None, 12, 12, 256)    │       590,080 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ batch_normalization_3           │ (None, 12, 12, 256)    │         1,024 │
│ (BatchNormalization)            │                        │               │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ max_pooling2d_3 (MaxPooling2D)  │ (None, 6, 6, 256)      │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ flatten (Flatten)               │ (None, 9216)           │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ dense (Dense)                   │ (None, 512)            │     4,719,104 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ dropout (Dropout)               │ (None, 512)            │             0 │
├─────────────────────────────────┼────────────────────────┼───────────────┤
│ dense_1 (Dense)                 │ (None, 4)              │         2,052 │
└─────────────────────────────────┴────────────────────────┴───────────────┘
 Total params: 5,895,332 (22.49 MB)
 Trainable params: 5,894,372 (22.49 MB)
 Non-trainable params: 960 (3.75 KB)
Epoch 1/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 242s 2s/step - accuracy: 0.3689 - loss: 6.8249 - val_accuracy: 0.3822 - val_loss: 2.6328
Epoch 2/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 204s 2s/step - accuracy: 0.4871 - loss: 2.5981 - val_accuracy: 0.5126 - val_loss: 1.2976
Epoch 3/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 193s 2s/step - accuracy: 0.5571 - loss: 1.1705 - val_accuracy: 0.6448 - val_loss: 0.9398
Epoch 4/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 193s 2s/step - accuracy: 0.6599 - loss: 0.8949 - val_accuracy: 0.7302 - val_loss: 0.7345
Epoch 5/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 141s 1s/step - accuracy: 0.6899 - loss: 0.8301 - val_accuracy: 0.6727 - val_loss: 0.9629
Epoch 6/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 141s 1s/step - accuracy: 0.7095 - loss: 0.7816 - val_accuracy: 0.7689 - val_loss: 0.6099
Epoch 7/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 141s 1s/step - accuracy: 0.7808 - loss: 0.6064 - val_accuracy: 0.6915 - val_loss: 0.8780
Epoch 8/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 157s 1s/step - accuracy: 0.8099 - loss: 0.5044 - val_accuracy: 0.7473 - val_loss: 0.6749
Epoch 9/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 204s 1s/step - accuracy: 0.8253 - loss: 0.4835 - val_accuracy: 0.7050 - val_loss: 0.7295
Epoch 10/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 165s 1s/step - accuracy: 0.8243 - loss: 0.4545 - val_accuracy: 0.7563 - val_loss: 0.7653
Epoch 11/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 183s 2s/step - accuracy: 0.8612 - loss: 0.3998 - val_accuracy: 0.8534 - val_loss: 0.4656
Epoch 12/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 178s 2s/step - accuracy: 0.8957 - loss: 0.2944 - val_accuracy: 0.9290 - val_loss: 0.2253
Epoch 13/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 199s 2s/step - accuracy: 0.9146 - loss: 0.2499 - val_accuracy: 0.9128 - val_loss: 0.2634
Epoch 14/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 156s 1s/step - accuracy: 0.9299 - loss: 0.2177 - val_accuracy: 0.9514 - val_loss: 0.1628
Epoch 15/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 144s 1s/step - accuracy: 0.9434 - loss: 0.1780 - val_accuracy: 0.8957 - val_loss: 0.2884
Epoch 16/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 145s 1s/step - accuracy: 0.9503 - loss: 0.1514 - val_accuracy: 0.9469 - val_loss: 0.1796
Epoch 17/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 146s 1s/step - accuracy: 0.9462 - loss: 0.1626 - val_accuracy: 0.9155 - val_loss: 0.2336
Epoch 18/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 158s 1s/step - accuracy: 0.9295 - loss: 0.2231 - val_accuracy: 0.8966 - val_loss: 0.3191
Epoch 19/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 156s 1s/step - accuracy: 0.9357 - loss: 0.2242 - val_accuracy: 0.8813 - val_loss: 0.3707
Epoch 20/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 153s 1s/step - accuracy: 0.9266 - loss: 0.2251 - val_accuracy: 0.9559 - val_loss: 0.1380
Epoch 21/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 153s 1s/step - accuracy: 0.9484 - loss: 0.1757 - val_accuracy: 0.8067 - val_loss: 0.6817
Epoch 22/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 152s 1s/step - accuracy: 0.9260 - loss: 0.2538 - val_accuracy: 0.9164 - val_loss: 0.2754
Epoch 23/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 149s 1s/step - accuracy: 0.9541 - loss: 0.1447 - val_accuracy: 0.9424 - val_loss: 0.1887
Epoch 24/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 142s 1s/step - accuracy: 0.9560 - loss: 0.1428 - val_accuracy: 0.9478 - val_loss: 0.1632
Epoch 25/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 142s 1s/step - accuracy: 0.9613 - loss: 0.1280 - val_accuracy: 0.9335 - val_loss: 0.1662
Epoch 26/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 142s 1s/step - accuracy: 0.9521 - loss: 0.1466 - val_accuracy: 0.9308 - val_loss: 0.2117
Epoch 27/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 142s 1s/step - accuracy: 0.9557 - loss: 0.1283 - val_accuracy: 0.9442 - val_loss: 0.1924
Epoch 28/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 141s 1s/step - accuracy: 0.9488 - loss: 0.1534 - val_accuracy: 0.9514 - val_loss: 0.1611
Epoch 29/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 179s 2s/step - accuracy: 0.9644 - loss: 0.1056 - val_accuracy: 0.9703 - val_loss: 0.1094
Epoch 30/30
116/116 ━━━━━━━━━━━━━━━━━━━━ 168s 1s/step - accuracy: 0.9715 - loss: 0.0910 - val_accuracy: 0.9514 - val_loss: 0.1449
116/116 ━━━━━━━━━━━━━━━━━━━━ 45s 382ms/step - accuracy: 0.9689 - loss: 0.0740
Training accuracy: 0.975861132144928
35/35 ━━━━━━━━━━━━━━━━━━━━ 16s 447ms/step - accuracy: 0.9512 - loss: 0.1305
Validation accuracy: 0.951438844203949
{'accuracy': [0.4062923789024353, 0.5047463774681091, 0.5899105072021484, 0.6669378876686096, 0.7111472487449646, 0.7276918888092041, 0.786004900932312, 0.8190941214561462, 0.835638701915741, 0.8464876413345337, 0.8795769214630127, 0.9088690280914307, 0.9229726195335388, 0.9300243854522705, 0.9454841613769531, 0.9503661394119263, 0.9484676122665405, 0.9335502982139587, 0.9308381080627441, 0.9416869878768921, 0.9490100145339966, 0.9387035369873047, 0.9604014158248901, 0.9568755030632019, 0.9601302146911621, 0.9579604268074036, 0.9574179649353027, 0.9525359272956848, 0.9690805673599243, 0.9726064801216125], 'loss': [5.355025291442871, 2.048494338989258, 1.0974739789962769, 0.8799699544906616, 0.7728302478790283, 0.7254624366760254, 0.5625121593475342, 0.4885992109775543, 0.45869123935699463, 0.4122953712940216, 0.34749338030815125, 0.26353973150253296, 0.2354293316602707, 0.21664710342884064, 0.1705349087715149, 0.15489032864570618, 0.15361768007278442, 0.19962573051452637, 0.22976769506931305, 0.1825019270181656, 0.16168254613876343, 0.2063818871974945, 0.12651246786117554, 0.13024158775806427, 0.13007426261901855, 0.13337966799736023, 0.125349223613739, 0.14576610922813416, 0.09418301284313202, 0.08705677092075348], 'val_accuracy': [0.38219425082206726, 0.5125899314880371, 0.644784152507782, 0.730215847492218, 0.6726618409156799, 0.7688848972320557, 0.6915467381477356, 0.7473021745681763, 0.7050359845161438, 0.7562949657440186, 0.8534172773361206, 0.9289568066596985, 0.9127697944641113, 0.951438844203949, 0.8956834673881531, 0.9469424486160278, 0.9154676198959351, 0.8965827226638794, 0.8812949657440186, 0.9559352397918701, 0.806654691696167, 0.9163669347763062, 0.9424460530281067, 0.9478417038917542, 0.9334532618522644, 0.9307553768157959, 0.9442446231842041, 0.951438844203949, 0.9703237414360046, 0.951438844203949], 'val_loss': [2.63279128074646, 1.2975777387619019, 0.9397972822189331, 0.7345355749130249, 0.9629037976264954, 0.6098745465278625, 0.8780261278152466, 0.6748912334442139, 0.7294688820838928, 0.7653099894523621, 0.4656074643135071, 0.22531677782535553, 0.26338109374046326, 0.1627596914768219, 0.288366436958313, 0.1795901507139206, 0.23359636962413788, 0.31910744309425354, 0.37069809436798096, 0.1380087435245514, 0.6816672682762146, 0.2753804326057434, 0.18874876201152802, 0.16322994232177734, 0.16618649661540985, 0.21170589327812195, 0.1924436390399933, 0.16109533607959747, 0.10936283320188522, 0.14485761523246765]}
Found 1112 files belonging to 4 classes.
1112/1112 ━━━━━━━━━━━━━━━━━━━━ 23s 20ms/step
2025-05-17 22:31:55.598110: I tensorflow/core/framework/local_rendezvous.cc:407] Local rendezvous is aborting with status: OUT_OF_RANGE: End of sequence
                    precision    recall  f1-score   support

Crown and Root Rot       0.91      0.96      0.94       239
     Healthy Wheat       0.95      0.94      0.95       373
         Leaf Rust       0.96      0.95      0.96       308
  Wheat Loose Smut       0.98      0.95      0.97       192

          accuracy                           0.95      1112
         macro avg       0.95      0.95      0.95      1112
      weighted avg       0.95      0.95      0.95      1112


Process finished with exit code 0
