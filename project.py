import librosa
import numpy as np
from dtw import *

sr = 8_000_000


ZB_files_original = [
    "8kHz ZB_01.wav",
    "8kHz ZB_02.wav",
    "8kHz ZB_03.wav",
    "8kHz ZB_04.wav",
    "8kHz ZB_05.wav",
    "8kHz ZB_06.wav",
    "8kHz ZB_07.wav",
    "8kHz ZB_08.wav",
    "8kHz ZB_09.wav",
    "8kHz ZB_10.wav"
]

PK_files_original = [
    "8K PK_1.wav",
    "8K PK_2.wav",
    "8K PK_3.wav",
    "8K PK_4.wav",
    "8K PK_5.wav",
    "8K PK_6.wav",
    "8K PK_7.wav",
    "8K PK_8.wav",
    "8K PK_9.wav",
    "8K PK_10.wav",
]

JF_files_original = [
    "8KHz_JF_01.wav",
    "8KHz_JF_02.wav",
    "8KHz_JF_03.wav",
    "8KHz_JF_04.wav",
    "8KHz_JF_05.wav",
    "8KHz_JF_06.wav",
    "8KHz_JF_07.wav",
    "8KHz_JF_08.wav",
    "8KHz_JF_09.wav",
    "8KHz_JF_09.wav",
]

HN_files_original = [
    "8K HN_1.wav",
    "8K HN_2.wav",
    "8K HN_3.wav",
    "8K HN_4.wav",
    "8K HN_5.wav",
    "8K HN_6.wav",
    "8K HN_7.wav",
    "8K HN_8.wav",
    "8K HN_9.wav",
    "8K HN_10.wav",
]

BJ_files_original = [
    "8kHz_BJ_01.wav",
    "8kHz_BJ_02.wav",
    "8kHz_BJ_03.wav",
    "8kHz_BJ_04.wav",
    "8kHz_BJ_05.wav",
    "8kHz_BJ_06.wav",
    "8kHz_BJ_07.wav",
    "8kHz_BJ_08.wav",
    "8kHz_BJ_09.wav",
    "8kHz_BJ_10.wav",
]


ZB_files_gsm = [
    "GSM ZB_01.wav",
    "GSM ZB_02.wav",
    "GSM ZB_03.wav",
    "GSM ZB_04.wav",
    "GSM ZB_05.wav",
    "GSM ZB_06.wav",
    "GSM ZB_07.wav",
    "GSM ZB_08.wav",
    "GSM ZB_09.wav",
    "GSM ZB_10.wav"
]

PK_files_gsm = [
    "GSM_PK_1.wav",
    "GSM_PK_2.wav",
    "GSM_PK_3.wav",
    "GSM_PK_4.wav",
    "GSM_PK_5.wav",
    "GSM_PK_6.wav",
    "GSM_PK_7.wav",
    "GSM_PK_8.wav",
    "GSM_PK_9.wav",
    "GSM_PK_10.wav",
]

JF_files_gsm = [
    "GSM JF_01.wav",
    "GSM JF_02.wav",
    "GSM JF_03.wav",
    "GSM JF_04.wav",
    "GSM JF_05.wav",
    "GSM JF_06.wav",
    "GSM JF_07.wav",
    "GSM JF_08.wav",
    "GSM JF_09.wav",
    "GSM JF_09.wav",
]

HN_files_gsm = [
    "GSM HN_1.wav",
    "GSM HN_2.wav",
    "GSM HN_3.wav",
    "GSM HN_4.wav",
    "GSM HN_5.wav",
    "GSM HN_6.wav",
    "GSM HN_7.wav",
    "GSM HN_8.wav",
    "GSM HN_10.wav",
]

BJ_files_gsm = [
    "GSM_BJ_01.wav",
    "GSM_BJ_02.wav",
    "GSM_BJ_03.wav",
    "GSM_BJ_04.wav",
    "GSM_BJ_05.wav",
    "GSM_BJ_06.wav",
    "GSM_BJ_07.wav",
    "GSM_BJ_08.wav",
    "GSM_BJ_09.wav",
    "GSM_BJ_10.wav",
]


ZB_file_group = [
    *ZB_files_original,
    *ZB_files_gsm,
]

PK_file_group = [
    *ZB_files_original,
    *ZB_files_gsm,
]

JF_file_group = [
    *ZB_files_original,
    *ZB_files_gsm,
]

HN_file_group = [
    *ZB_files_original,
    *ZB_files_gsm,
]

BJ_file_group = [
    *ZB_files_original,
    *ZB_files_gsm,
]


ZB_file_tuples = []
PK_file_tuples = []
JF_file_tuples = []
HN_file_tuples = []
BJ_file_tuples = []

file_tuples = []


for file in ZB_file_group:
    loaded_file = librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)
    file_tuples.append((file, loaded_file))
    ZB_file_tuples.append((file, loaded_file))

for file in PK_file_group:
    loaded_file = librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)
    file_tuples.append((file, loaded_file))
    PK_file_tuples.append((file, loaded_file))

for file in JF_file_group:
    loaded_file = librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)
    file_tuples.append((file, loaded_file))
    JF_file_tuples.append((file, loaded_file))

for file in HN_file_group:
    loaded_file = librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)
    file_tuples.append((file, loaded_file))
    HN_file_tuples.append((file, loaded_file))

for file in BJ_file_group:
    loaded_file = librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)
    file_tuples.append((file, loaded_file))
    BJ_file_tuples.append((file, loaded_file))


def calculate_distance(file1, file2):
    file1_mfccs = librosa.feature.mfcc(y=file1, sr=sr, n_mfcc=14, n_fft=2048, hop_length=1024)
    file2_mfccs = librosa.feature.mfcc(y=file2, sr=sr, n_mfcc=14, n_fft=2048, hop_length=1024)

    query = np.transpose(file1_mfccs[1:, :])
    reference = np.transpose(file2_mfccs[1:, :])

    alignment = dtw(query, reference, keep_internals=True, dist_method="euclidean", step_pattern='symmetric2')

    distance_normalized = alignment.distance / (query.size + reference.size)

    return distance_normalized


def compare_distances_with_names(item1, item2):
    return item1[1] - item2[1]

def get_all_distances_sorted(file_name, file):
    distances = []

    for (file2_name, file2) in file_tuples:
        if (file_name == file2_name): continue
        print("calculating distance from file" + file_name + "to file " + file2_name)

        distance = calculate_distance(file[0], file2[0])

        distances.append((file2_name, distance))

    distances_sorted = sorted(distance, compare=compare_distances_with_names)

    return distances_sorted



def calculate_distances_for_one_group(group, group_code):
    for (file_name, file) in group:
        distances = get_all_distances_sorted(file_name, file)

        print("first 19 distances for file " + file) 

        for i in range(19):
            print(distances[i])

        return


calculate_distances_for_one_group(ZB_file_tuples, "ZB")