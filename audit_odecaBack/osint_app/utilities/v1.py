import os
import json
import time
import re
from datetime import datetime
from playwright.sync_api import sync_playwright, TimeoutError

# --- CONFIGURATION ---
KEYWORD = "avancer du M23 sur le territoire congolais"
SEARCH_URL = f"https://www.facebook.com/search/posts?q={KEYWORD.replace(' ', '%20')}"
EMAIL = "mushotaraphael09@gmail.com"
PASSWORD = "KALUBAndike2506"
SESSION_DIR = "./fb_session"

# --- FONCTIONS DE DÉBOGAGE ---
def debug_container(container, name="Conteneur"):
    """Fonction de débogage pour un conteneur"""
    print(f"\n🔍 === DÉBOGAGE {name} ===")
    try:
        if container.is_visible():
            bounding_box = container.bounding_box()
            print(f"📐 Dimensions: {bounding_box}")
        else:
            print("⚠️ Conteneur non visible")
        
        classes = container.get_attribute('class')
        print(f"🏷️ Classes CSS: {classes}")
        
        elem_id = container.get_attribute('id')
        print(f"🔖 ID: {elem_id}")
        
        role = container.get_attribute('role')
        print(f"🎭 Role: {role}")
        
        text_preview = container.inner_text()[:200] if container.inner_text() else "Pas de texte"
        print(f"📝 Texte visible (200 chars): {text_preview}")
        
        # Compter les éléments enfants
        child_count = container.evaluate("element => element.childElementCount")
        print(f"👶 Nombre d'enfants: {child_count}")
        
        # Vérifier les attributs data-*
        try:
            attributes = container.evaluate("""element => {
                const attrs = {};
                for (const attr of element.attributes) {
                    if (attr.name.startsWith('data-')) {
                        attrs[attr.name] = attr.value.length > 100 ? 
                            attr.value.substring(0, 100) + "..." : attr.value;
                    }
                }
                return attrs;
            }""")
            if attributes:
                print("🔗 Data attributes:")
                for key, value in attributes.items():
                    print(f"    {key}: {value}")
        except:
            print("❌ Impossible de récupérer les data attributes")
            
    except Exception as e:
        print(f"❌ Erreur de débogage: {e}")
    print(f"=============================\n")

def test_selectors(page):
    """Tester différents sélecteurs pour trouver les posts"""
    print("\n🧪 === TEST DES SÉLECTEURS ===")
    
    selectors_to_test = [
        "div[role='feed']",
        "div[role='main']",
        "div[data-pagelet='SearchResults']",
        "div[aria-label*='Fil']",
        "div[aria-label*='Actualités']",
        "div.x1yztbdb",  # Classes CSS courantes de Facebook
        "div.x1lliihq",
        "div.x1qjc9v5",
        "div.x1lq5wgf",
        "div.x78zum5",
    ]
    
    for selector in selectors_to_test:
        try:
            elements = page.query_selector_all(selector)
            print(f"🔍 Sélecteur '{selector}': {len(elements)} éléments trouvés")
            
            if elements:
                # Afficher info sur le premier élément
                first = elements[0]
                classes = first.get_attribute('class') or "Pas de classe"
                role = first.get_attribute('role') or "Pas de rôle"
                text = first.inner_text()[:50] if first.inner_text() else "Pas de texte"
                print(f"   📍 Premier - Classes: {classes[:50]}")
                print(f"   🎭 Premier - Role: {role}")
                print(f"   📝 Premier - Text (50 chars): {text}")
                
                # Vérifier si c'est un bon candidat
                if len(elements) == 1 and "feed" in role.lower():
                    print(f"   ✅ BON CANDIDAT - Unique et rôle 'feed'")
        except Exception as e:
            print(f"   ❌ Erreur avec le sélecteur: {e}")
    
    print("=============================\n")

def find_posts_with_heuristics(page):
    """Chercher les posts avec plusieurs méthodes"""
    print("\n🔎 === RECHERCHE HEURISTIQUE DES POSTS ===")
    
    # Méthode 1: Chercher des divs avec beaucoup de texte
    all_divs = page.query_selector_all("div")
    print(f"Total de divs sur la page: {len(all_divs)}")
    
    potential_posts = []
    for div in all_divs[:300]:  # Limiter pour performance
        try:
            text = div.inner_text()
            if len(text) > 150:  # Les posts ont généralement du texte
                # Vérifier les indicateurs de post Facebook
                has_like = "J'aime" in text or "Like" in text
                has_comment = "Commenter" in text or "Comment" in text
                has_share = "Partager" in text or "Share" in text
                
                if has_like or has_comment or has_share:
                    # Extraire un peu de HTML pour analyse
                    html = div.inner_html()[:100] if div.inner_html() else ""
                    
                    print(f"\n📄 POST POTENTIEL ({len(text)} chars):")
                    print(f"   📝 Début du texte: {text[:100]}...")
                    print(f"   🏷️ Classes: {div.get_attribute('class')[:50]}")
                    print(f"   🔗 HTML (100 chars): {html}")
                    
                    potential_posts.append(div)
        except:
            continue
    
    print(f"\n✅ {len(potential_posts)} posts potentiels trouvés")
    return potential_posts

# --- NOUVELLE FONCTION DE NETTOYAGE ---
def clean_facebook_text(text):
    if not text:
        return ""
    # 1. Supprimer les répétitions de "Facebook"
    text = re.sub(r'(Facebook\s*){2,}', '', text, flags=re.IGNORECASE)
    # 2. Supprimer les lettres isolées verticales (e r d n o o s...)
    text = re.sub(r'(?m)^[a-zA-Z\s]\s*$', '', text)
    # 3. Supprimer les bruits d'interface courants
    noise = [
        r"Commenter en tant que .*", r"\d+ discussions non lues", 
        r"Nombre de notifications non lues.*", r"Résultats de la recherche",
        r"Filtres", r"Tous|Personnes|Reels|Marketplace|Pages|Groupes|Évènements",
        r"Toutes les réactions :", r"J'aime|Commenter|Partager|Suivre",
        r"\d+\s*(partages?|commentaires?)", r"En voir plus", r"Information à vérifier"
    ]
    for pattern in noise:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)
    # 4. Garder les lignes significatives et supprimer les espaces en trop
    lines = [line.strip() for line in text.split('\n') if len(line.strip()) > 5]
    return "\n".join(lines).strip()

def scrape_facebook_posts():
    results = []
    
    if not os.path.exists(SESSION_DIR):
        os.makedirs(SESSION_DIR)

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch_persistent_context(
                SESSION_DIR,
                headless=False,
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                viewport={"width": 1280, "height": 720},
                args=["--start-maximized", "--disable-blink-features=AutomationControlled", "--disable-infobars"],
                slow_mo=100,
                timeout=120000
            )
            
            page = browser.new_page()
            page.set_default_timeout(90000)
            
            print("🌐 Chargement de Facebook (mode rapide)...")
            print("🔑 Tentative de connexion directe...")
            page.goto(SEARCH_URL, wait_until="domcontentloaded", timeout=60000)
            time.sleep(5)
            
            if page.query_selector("input[name='email']") or "login" in page.url:
                print("📝 Formulaire de connexion détecté...")
                try:
                    email_field = page.query_selector("input[name='email'], input[type='email'], #email")
                    if email_field:
                        email_field.fill(EMAIL)
                        time.sleep(1)
                    password_field = page.query_selector("input[name='pass'], input[type='password'], #pass")
                    if password_field:
                        password_field.fill(PASSWORD)
                        time.sleep(1)
                    login_button = page.query_selector("button[name='login'], button[type='submit'], [data-testid='royal_login_button']")
                    if login_button:
                        login_button.click()
                    else:
                        page.keyboard.press("Enter")
                    print("⏳ Attente connexion...")
                    time.sleep(10)
                except Exception as e:
                    print(f"⚠️ Erreur connexion auto: {e}")
                    input("👉 Connectez-vous MANUELLEMENT dans le navigateur, puis appuyez sur ENTRÉE ici...")
            
            if "search" not in page.url:
                print("🔍 Chargement page recherche...")
                page.goto(SEARCH_URL, wait_until="domcontentloaded", timeout=60000)
                time.sleep(5)
            
            # === DÉBOGAGE AVANT SCRAPING ===
            print("\n" + "="*50)
            print("🧐 PHASE DE DÉBOGAGE")
            print("="*50)
            
            # 1. Tester les sélecteurs
            test_selectors(page)
            
            # 2. Vérifier le conteneur principal
            print("🔍 Recherche du conteneur principal (role='feed')...")
            feed_container = page.locator("div[role='feed']").first
            
            if feed_container.is_visible():
                print("✅ Conteneur 'feed' trouvé et visible")
                debug_container(feed_container, "Feed Principal")
                
                # Prendre une capture d'écran
                feed_container.screenshot(path="feed_container_debug.png")
                print("📸 Capture d'écran sauvegardée: feed_container_debug.png")
                
                # Analyser la structure interne
                print("\n🔬 Analyse de la structure interne...")
                all_divs_in_feed = feed_container.locator("div").all()
                print(f"📊 Nombre total de divs dans le feed: {len(all_divs_in_feed)}")
                
                # Analyser les 10 premiers divs pour comprendre la structure
                print("\n📋 Analyse des 10 premiers divs enfants:")
                for i, div in enumerate(all_divs_in_feed[:10]):
                    try:
                        classes = div.get_attribute('class') or "Pas de classe"
                        text = div.inner_text()[:50] if div.inner_text() else "Pas de texte"
                        print(f"  Div {i+1}: Classes='{classes[:30]}...', Text='{text}'")
                    except:
                        print(f"  Div {i+1}: Erreur d'analyse")
            else:
                print("❌ Conteneur 'feed' non trouvé ou non visible")
                
                # Sauvegarder le HTML pour inspection
                html_content = page.content()
                with open("debug_page.html", "w", encoding="utf-8") as f:
                    f.write(html_content)
                print("💾 HTML sauvegardé dans debug_page.html")
            
            # 3. Recherche heuristique
            potential_posts = find_posts_with_heuristics(page)
            
            print("\n" + "="*50)
            print("🚀 DÉBUT DU SCRAPING")
            print("="*50)
            
            print("🔄 Début du scrolling...")
            seen_hashes = set()
            
            for scroll_num in range(4):
                print(f"\n📜 Scroll {scroll_num + 1}/4")
                for i in range(3):
                    page.evaluate(f"window.scrollBy(0, {500 + i*200})")
                    time.sleep(2)
                time.sleep(3)
                
                # Choisir la méthode de sélection des posts
                use_feed_container = feed_container.is_visible()
                
                if use_feed_container:
                    print("🔍 Utilisation du feed_container pour trouver les posts...")
                    # Essayer différents patterns dans le feed_container
                    post_candidates = []
                    
                    # Pattern 1: Divs avec beaucoup de texte
                    all_divs = feed_container.locator("div").all()
                    for div in all_divs:
                        try:
                            text = div.inner_text()
                            if len(text) > 100 and any(x in text.lower() for x in ['partag', 'like', 'comment']):
                                post_candidates.append(div)
                        except:
                            continue
                    
                    print(f"📊 {len(post_candidates)} candidats trouvés dans le feed_container")
                else:
                    print("🔍 Utilisation de la recherche heuristique globale...")
                    post_candidates = find_posts_with_heuristics(page)
                
                # Traitement des posts
                for post in post_candidates[:50]:  # Limiter pour éviter les doublons
                    try:
                        post_text_raw = post.inner_text()
                        post_text = clean_facebook_text(post_text_raw)
                        
                        if not post_text or len(post_text) < 50: 
                            continue

                        # Extraction de l'auteur
                        lines = post_text.split('\n')
                        author_name_from_text = lines[0] if lines else "Inconnu"
                        author = author_name_from_text
                        author_url = None

                        # Essayer de trouver le lien de l'auteur
                        try:
                            # Plusieurs méthodes pour trouver le lien
                            author_link_locator = post.locator(f'a[role="link"]:has-text("{author_name_from_text}")').first
                            
                            if not author_link_locator.is_visible():
                                # Essayer une autre méthode
                                author_link_locator = post.locator('a[role="link"]').first
                            
                            if author_link_locator.is_visible():
                                author_url = author_link_locator.get_attribute('href')
                                retrieved_author_name = author_link_locator.inner_text()
                                if retrieved_author_name:
                                    author = retrieved_author_name.strip()
                        except:
                            pass

                        print("\n" + "*"*50)
                        print("📄 NOUVEAU POST TROUVÉ")
                        print(f"👤 Auteur: {author}")
                        print(f"🔗 URL auteur: {author_url if author_url else 'N/A'}")
                        print(f"📝 Contenu (premiers 300 chars):")
                        print(post_text[:300])
                        print("*"*50 + "\n")
                        
                        # Vérifier les doublons
                        text_hash = hash(post_text[:200])
                        if text_hash not in seen_hashes:
                            seen_hashes.add(text_hash)
                            
                            # Extraction de la date
                            date = "Inconnue"
                            for line in lines:
                                if any(word in line.lower() for word in ["min", "heure", "jour", "semaine", "mois", "ans", "an", "h"]):
                                    date = line
                                    break
                            
                            message = lines[1] if len(lines) > 1 else post_text[:200]
                            
                            results.append({
                                "keyword": KEYWORD,
                                "author": author[:100],
                                "author_url": author_url,
                                "date": date[:50],
                                "text": message[:500],
                                "full_text": post_text[:1000],
                                "scraped_at": datetime.now().isoformat(),
                                "scroll": scroll_num,
                                "source": "feed_container" if use_feed_container else "heuristic"
                            })
                            print(f"✅ Post {len(results)} ajouté: {author[:30]}...")
                        else:
                            print(f"⏭️  Doublon ignoré: {author[:30]}...")
                    except Exception as e:
                        print(f"❌ Erreur traitement post: {e}")
                        continue
                
                if len(results) >= 30:
                    print(f"🎯 Limite de {len(results)} posts atteinte!")
                    break
            
            browser.close()
        except Exception as e:
            print(f"❌ Erreur majeure: {e}")
            import traceback
            traceback.print_exc()
            if 'browser' in locals(): 
                browser.close()
    
    if results:
        filename = f"fb_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"\n✅ SUCCÈS! {len(results)} posts sauvegardés dans {filename}")
        
        # Aperçu des résultats
        print("\n📊 APERÇU DES RÉSULTATS:")
        for i, result in enumerate(results[:5]):
            print(f"{i+1}. {result['author']} - {result['date']}")
            print(f"   {result['text'][:100]}...")
            print()
    else:
        print("\n❌ AUCUN RÉSULTAT.")

if __name__ == "__main__":
    scrape_facebook_posts()