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


file_groups = [
    ZB_files_original,
    ZB_files_gsm,
    PK_files_original,
    PK_files_gsm,
    JF_files_original,
    JF_files_gsm,
    HN_files_original,
    HN_files_gsm,
    BJ_files_original,
    BJ_files_gsm
]


file_tuples = []


for group in file_groups:
    for file in group:
        file_tuples.append((file, librosa.load("waves/" + file, sr=sr, mono=True,  dtype=np.float32)))


def calculate_distance(file1, file2):
    file1_mfccs = librosa.feature.mfcc(y=file1, sr=sr, n_mfcc=14, n_fft=2048, hop_length=1024)
    file2_mfccs = librosa.feature.mfcc(y=file2, sr=sr, n_mfcc=14, n_fft=2048, hop_length=1024)

    query = np.transpose(file1_mfccs[1:, :])
    reference = np.transpose(file2_mfccs[1:, :])

    alignment = dtw(query, reference, keep_internals=True, dist_method="euclidean", step_pattern='symmetric2')

    distance_normalized = alignment.distance / (query.size + reference.size)

    return distance_normalized


def compare(item1, item2):
    return a
    pass

    musisz w jakis sposob pogrupowac po mówcach, potem potrzeba liczyc statystyki uwzgledniające to


for (file1_name, file1) in file_tuples:
    print("calcualting distance to ", file1_name)

    distances = []

    for (file2_name, file2) in file_tuples:
        if (file1_name == file2_name): continue

        distance = calculate_distance(file1, file2)

        distances.append((file2_name, distance))

    distances_sorted = sorted(distance, compare=compare)
