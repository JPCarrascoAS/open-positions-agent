from bs4 import BeautifulSoup
import requests

class ScrapRequirements:
    def __init__(self):
        self.base_url = "https://www.assuresoft.com"
        self.careers_url = "/careers/open-positions"

    def _main_content_h3s(self, job_content):
        for h3 in job_content.find_all("h3"):
            if h3.find_parent("div", class_="content-conclusion"):
                continue
            yield h3

    def section_bullet_texts(self, job_content, heading: str) -> list[str]:
        """Collect stripped text from every ``ul > li`` after ``heading`` until the next ``h3`` or ``.content-conclusion``."""
        want = heading.casefold()
        start = next(
            (h for h in self._main_content_h3s(job_content) if h.get_text(strip=True).casefold() == want),
            None,
        )
        if start is None:
            return []

        items: list[str] = []
        for sib in start.next_siblings:
            if not getattr(sib, "name", None):
                continue
            if sib.name == "h3":
                break
            if sib.name == "div" and "content-conclusion" in (sib.get("class") or []):
                break
            if sib.name == "ul":
                items.extend(
                    li.get_text(strip=True)
                    for li in sib.find_all("li", recursive=False)
                )
        return items

    def get_job_urls(self) -> list[str]:
        response = requests.get(self.base_url + self.careers_url)
        soup = BeautifulSoup(response.text, "html.parser")
        jobsList = soup.find_all("li", class_="job-target")
        jobs = []
        for job in jobsList:
            jobs.append({
                "title": job.span.strong.text,
                "url": job.a["href"]
            })
        return jobs

    def get_jobs_info(self) -> list[dict]:
        job_urls = self.get_job_urls()
        job_info = []
        print('Fetching Assuresoft Open Positions...')
        for i, job_url in enumerate(job_urls, start=1):
            print(f"{i}. {job_url['title']}")
            response = requests.get(self.base_url + job_url["url"])
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            job_content = soup.find("div", class_="job-content")
            if job_content is None:
                print(f"No .job-content for {job_url['title']!r} — {self.base_url}{job_url['url']}")
                continue
            job_info.append({
                "title": job_url["title"],
                "url": job_url["url"],
                "requirements": self.section_bullet_texts(job_content, "Requirements"),
                "responsibilities": self.section_bullet_texts(job_content, "Responsibilities")
            })
        print('Finished Fetching.')

        return job_info
