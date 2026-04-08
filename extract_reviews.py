from google_play_scraper import Sort, reviews
import pandas as pd

def extract_nubank_reviews():
    # Extraindo 1000 avaliações do Nubank (com.nu.production)
    result, continuation_token = reviews(
        'com.nu.production',
        lang='pt',
        country='br',
        sort=Sort.NEWEST,
        count=1000
    )
    
    df = pd.DataFrame(result)
    df.to_csv('nubank_reviews.csv', index=False)
    print(f"Extraídas {len(df)} avaliações.")

if __name__ == "__main__":
    extract_nubank_reviews()
