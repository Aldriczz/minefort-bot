from curl_cffi import requests

headers = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.8",
    "priority": "u=1, i",
    "referer": "https://minefort.com/dashboard",
    "sec-ch-ua": '"Chromium";v="158", "Not.A/Brand";v="24", "Brave";v="158"',
    "sec-ch-ua-arch": '"x86"',
    "sec-ch-ua-bitness": '"64"',
    "sec-ch-ua-full-version-list": '"Chromium";v="158.0.0.0", "Not.A/Brand";v="24.0.0.0", "Brave";v="158.0.0.0"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-model": '""',
    "sec-ch-ua-platform": '"Windows"',
    "sec-ch-ua-platform-version": '"19.0.0"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36",
    "cookie": 'i18n_redirected=en; crisp-client%2Fsession%2F68d1b6d4-d6c1-401f-9d1d-c99c145f6485=session_216d95d8-e6a9-4df8-aa15-6f8951602d43%3ATHbxgtsaHZVBed5Xzs74Q4EJlm1TB%2F%2F4QOtlkmXsjek; g_state={"i_l":0,"i_ll":1796190520336,"i_b":"oKsVzKB2HO0Uq5Hl8BqMz+jTnan1/iE3fTGHUrMqoT4","i_e":{"enable_itp_optimization":24},"i_et":1796190520336}; __Secure-minefort.session_token=8W9VnZh64qu99RxjEmt4WVJBFGhMfTcu.IFQtwxWNGsV3IqwGJ5lyWQTG7sJivCsX2uSmnUmbPXY%3D; __Secure-minefort.session_token_multi-8w9vnzh64qu99rxjemt4wvjbfghmftcu=8W9VnZh64qu99RxjEmt4WVJBFGhMfTcu.IFQtwxWNGsV3IqwGJ5lyWQTG7sJivCsX2uSmnUmbPXY%3D; studio-model=tencent%2Fhy4-flash; workspace-sort=players; workspace-layout=grid; ph_phc_pCVpzy5tgb6Ej57B9otzHMUOncjEDZkdHZ8U0Jlp8bj_posthog=%7B%22%24device_id%22%3A%2201a1ab4a-98a6-735a-bf2a-8b1da1ab86a9%22%2C%22distinct_id%22%3A%2250a52021-cfa3-401d-ac5b-87343e34af18%22%2C%22%24sesid%22%3A%5Bnull%2Cnull%2Cnull%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22https%3A%2F%2Fsearch.brave.com%2F%22%2C%22u%22%3A%22https%3A%2F%2Fminefort.com%2F%22%7D%2C%22%24user_state%22%3A%22identified%22%7D; cf_clearance=CjRlJ3CffW2aZowIzebw3KxF2-Hq24pqkwO5ytmLDH4YtPeQ_ZVAy0M4Fm_At3OY9PCSmgdaU5WeOL2RQHhrgmZfpG1yiLKEwaRKzuENt4F4V4MwA1wzjrRvz-DM-UUZwkWR6uzrQnLjHhVCuXW0QTwWkDUHQTQkF2G5UNx5Ych4c0d5mJHbMtAyA2NgvuO9fpF4YksftsQ0nMvqixMlrvi6OwGPPVWorS2_j5G8wXP3DE6q-Qg13xu4LKSbp1iJtd5An7mlyjgN0-o3G2aECh0QNvQ76fDGKTNN9hgzC8hzHK4xUVlrso_Nl3yR_q0cIgv0bsvBZvKxBtgvMU-6iat8pQlwbOhAaYzIxAArdQn-Hwbwn8uvXCAHpjv7NquWg018geFu69kVrn4JDfAbdLnLk9qPKpL2aR_EaHZrjcuzm9Vq6bzFgW6IgietFTOiSC5JKetwuJeYPp9mJgVmUnv7WH4_Qwjj1xJ41uDM-lEpCtBhmzUuBUPrb4DVG9e8AIQPshYmXklM-xANpp6sRW6thszoUwzKcEppMeEnBkUDTvao0R7uuo2Qaredyy8miTyBat3IAy_Mscg1XbTNPEQukyBT1mNuXQ'
}

response = requests.get(
    "https://minefort.com/api/v1/workloads",
    headers=headers,
    impersonate="chrome"
)

print("Status:", response.status_code)
print(response.text)
