from celery import shared_task
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from movies.models import Filme

@shared_task
def scrape_imdb_popular():
    timeout = 10
    
    # Setup headless browser for background task processing
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    options.add_argument('--disable-blink-features=AutomationControlled')
    driver = webdriver.Chrome(options=options)
    
    url = "https://www.imdb.com/chart/moviemeter/"
    try:
        driver.get(url)
        wait = WebDriverWait(driver, 20)

        li_elements = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item"))
        )

        print(f"Found {len(li_elements)} items.\n" + "-" * 40)

        for li in li_elements:

            def get_text(css_selector):
                elements = li.find_elements(By.CSS_SELECTOR, css_selector)
                return elements[0].text if elements else None

            title = get_text(".ipc-title__text")
            ranking = get_text('[data-testid="title-list-item-ranking"] .ipc-signpost__text')
            if ranking:
                try:
                    ranking = int(ranking.replace("#", ""))
                except ValueError:
                    ranking = 0
            else:
                ranking = 0

            year = get_text(".cli-title-metadata li:nth-child(1)")
            duration = get_text(".cli-title-metadata li:nth-child(2)")
            
            if duration is not None:
                try:
                    if len(duration.split(" ")) != 2:
                        duration = int(duration.split(" ")[0].replace("h", "")) * 60
                    else:
                        duration = int(duration.split(" ")[0].replace("h", "")) * 60 + int(
                            duration.split(" ")[1].replace("m", ""))
                except ValueError:
                    duration = None

            age_rating = get_text(".cli-title-metadata li:nth-child(3)")
            
            imdb_rating = get_text("span.ipc-rating-star--rating")
            if imdb_rating is not None:
                try:
                    imdb_rating = float(imdb_rating.replace(",", "."))
                except ValueError:
                    imdb_rating = None

            raw_votes = get_text("span.ipc-rating-star--voteCount")
            vote_count = raw_votes.strip(" ()") if raw_votes is not None else None
            if vote_count is not None:
                try:
                    if len(vote_count.split(" ")) != 1:
                        if "mil" in vote_count.split(" ")[1]:
                            vote_count=int(float(vote_count.split(" ")[0].replace(",", ".")) * 1000)
                        elif "mi" in vote_count.split(" ")[1]:
                            vote_count=int(float(vote_count.split(" ")[0].replace(",", ".")) * 1000000)
                        else:
                            vote_count=int(vote_count)
                    else:
                        vote_count=int(vote_count)
                except ValueError:
                    vote_count = 0
            else:
                vote_count = 0

            # Save the scraped data into the Django model
            if title:
                Filme.objects.update_or_create(
                    titulo=title,
                    defaults={
                        "data_lancamento": year,
                        "duracao": duration,
                        "classificacao": age_rating,
                        "nota": imdb_rating,
                        "popularidade": ranking,
                        "contagem_votos": vote_count,
                    }
                )
                print(f"Saved/Updated: {title}")

        print("-" * 40)
        print("Successfully updated database with IMDb data!")

    finally:
        driver.quit()
