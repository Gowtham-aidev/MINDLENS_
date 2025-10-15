#!/usr/bin/env python3
"""
Mental Health Support Service using Gemini AI (with Web Access and Fallbacks)
"""

import json
import google.generativeai as genai
from typing import List, Dict

class MentalHealthService:
    """Service to find nearby mental health hospitals using Gemini AI with live search."""
    
    def __init__(self, api_key: str = "AIzaSyC0-yGHrttMCdG_GyxEPT8XRcxWpw9Fj"):
        """Initialize the service with Gemini API key."""
        self.api_key = api_key
        try:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel("gemini-1.5-pro-latest")
            self.api_available = True
        except Exception as e:
            print(f"⚠️ Warning: Gemini API not available: {e}")
            self.api_available = False

    # -----------------------------------------------------------------------
    # Gemini-powered hospital search
    # -----------------------------------------------------------------------
    def find_nearby_hospitals(self, user_location: str) -> List[Dict[str, str]]:
        """Find nearby mental health hospitals using Gemini AI."""
        try:
            if not self.api_available:
                return self._get_fallback_hospitals(user_location)
            
            prompt = f"""
You are an intelligent assistant with live internet access.

Find verified mental health hospitals, psychiatric clinics, and counseling centers near "{user_location}".
Search the web to gather accurate, current information.

Return ONLY a JSON array (no text outside JSON):
[
  {{
    "name": "Hospital Name",
    "address": "Full Address",
    "contact_number": "Phone number or helpline",
    "website": "Official website (if available)"
  }}
]

Rules:
- Perform live web searches for real, updated data.
- Include at least 3–5 hospitals near "{user_location}".
- If information is missing, leave it as an empty string "".
- Do not include markdown, explanations, or extra text.
"""
            response = self.model.generate_content(prompt)
            response_text = response.text.strip()

            for tag in ["```json", "```", "JSON", "json"]:
                response_text = response_text.replace(tag, "")
            response_text = response_text.strip()

            if "[" in response_text:
                response_text = response_text[response_text.find("["):]
            elif "{" in response_text:
                response_text = response_text[response_text.find("{"):]

            hospitals = json.loads(response_text)

            cleaned_hospitals = []
            for hospital in hospitals:
                if isinstance(hospital, dict):
                    cleaned_hospitals.append({
                        "name": hospital.get("name", "").strip(),
                        "address": hospital.get("address", "").strip(),
                        "contact_number": hospital.get("contact_number", "").strip(),
                        "website": hospital.get("website", "").strip(),
                    })

            if not cleaned_hospitals:
                raise ValueError("Empty response or no valid hospitals found.")

            return cleaned_hospitals

        except Exception as e:
            print(f"❌ Error finding hospitals: {e}")
            return self._get_fallback_hospitals(user_location)

    # -----------------------------------------------------------------------
    # Fallback hospital data (offline mode)
    # -----------------------------------------------------------------------
    def _get_fallback_hospitals(self, user_location: str) -> List[Dict[str, str]]:
        """Fallback hospital list if Gemini fails or no web access."""
        location_lower = user_location.lower()

        hospitals = []

        # -------------------------------------------------------------------
        # Vellore
        # -------------------------------------------------------------------
        if "vellore" in location_lower:
            hospitals.extend([
                {
                    "name": "Christian Medical College (CMC) – Dept. of Psychiatry, Mental Health Centre (MHC)",
                    "address": "Bagayam, Vellore 632002",
                    "contact_number": "0416-2284516",
                    "website": "https://www.cmch-vellore.edu/psychiatry"
                },
                {
                    "name": "Christian Medical College (CMC) Main Campus",
                    "address": "Ida Scudder Rd, Vellore 632004",
                    "contact_number": "+91-80003-38855 / +91-93852-85928",
                    "website": "https://www.cmch-vellore.edu"
                },
                {
                    "name": "Sri Narayani Hospital & Research Centre – Psychiatry",
                    "address": "Azad Rd, Sripuram/Thirumalaikodi, Vellore 632055",
                    "contact_number": "0416-2206300 / 99522-81684",
                    "website": "https://www.narayanihospital.com"
                },
                {
                    "name": "Govt. Vellore Medical College Hospital – Dept. of Psychiatry",
                    "address": "Adukamparai, Vellore 632011",
                    "contact_number": "0416-2260900",
                    "website": "https://www.vmcvlr.tn.gov.in"
                }
            ])

        # -------------------------------------------------------------------
        # Coimbatore
        # -------------------------------------------------------------------
        elif "coimbatore" in location_lower:
            hospitals.extend([
                {
                    "name": "Vazhikatti Mental Health Centre & Research Institute",
                    "address": "Nehru St, behind Fun Republic Mall, Avinashi Rd, Peelamedu, Coimbatore 641004",
                    "contact_number": "+91-89408-00500",
                    "website": "https://www.vazhikatti.com"
                },
                {
                    "name": "Naveen Hospital (Psychiatry & Rehab)",
                    "address": "Raja Nagar, Trichy Rd, Coimbatore 641028",
                    "contact_number": "0422-2317065 / 98434-60660 / 75400-40198",
                    "website": "https://www.naveenhospital.com"
                },
                {
                    "name": "PSG Hospitals – Department of Psychiatry",
                    "address": "Peelamedu, Coimbatore 641004",
                    "contact_number": "0422-4345139 / 0422-4587530",
                    "website": "https://www.psghospitals.com"
                },
                {
                    "name": "Kovai Medical Center & Hospital (KMCH) – Psychological Medicine",
                    "address": "99A Avinashi Rd, Coimbatore 641014",
                    "contact_number": "0422-6806000",
                    "website": "https://www.kmchhospitals.com"
                },
                {
                    "name": "G. Kuppuswamy Naidu Memorial (GKNM) Hospital – Psychiatry",
                    "address": "1088/1089 Avinashi Rd, Coimbatore 641037",
                    "contact_number": "0422-430-5212 / 430-9430",
                    "website": "https://www.gknmhospital.org"
                },
                {
                    "name": "Bodhi Mind Care & Wellness Centre",
                    "address": "Pillar 127, Avinashi Rd, Peelamedu 641004; OP: 56–57, GV Residency, Uppilipalayam 641005",
                    "contact_number": "+91-97512-33456 / +91-89255-99247",
                    "website": "https://www.bodhimindcarehospital.com"
                }
            ])

        # -------------------------------------------------------------------
        # Chennai
        # -------------------------------------------------------------------
        elif "chennai" in location_lower:
            hospitals.extend([
                {
                    "name": "Serene Life Hospital (Psychiatry & De-addiction)",
                    "address": "No.15/1, AVN Complex, Vanagaram Service Rd, Vanagaram, Chennai 600095",
                    "contact_number": "99400-04145 / 04146",
                    "website": "https://www.serenelifehospital.org"
                },
                {
                    "name": "Shadithya Hospital (Psychiatry & Rehab)",
                    "address": "No.7, Tannery St, Pallavaram, Chennai 600043",
                    "contact_number": "044-22640745 / 22640845 / +91-89397-29999",
                    "website": "https://www.shadithyahospital.com"
                },
                {
                    "name": "SCARF – Schizophrenia Research Foundation",
                    "address": "R/7A North Main Rd, Anna Nagar (W Extn.), Chennai 600101",
                    "contact_number": "044-2615-3971 / 2615-1073",
                    "website": "https://www.scarfedu.org"
                },
                {
                    "name": "The Banyan",
                    "address": "6th Main Rd, Mogappair Eri Scheme, Mogappair, Chennai 600037",
                    "contact_number": "+91-96771-21099",
                    "website": "https://www.thebanyan.org"
                },
                {
                    "name": "Dr. Kamakshi Memorial Hospital – Psychiatry",
                    "address": "1 Radial Rd, Pallikaranai, Chennai 600100",
                    "contact_number": "+91-44-7120-0200",
                    "website": "https://www.drkmh.com/psychiatry"
                }
            ])

        # -------------------------------------------------------------------
        # Bihar (Patna)
        # -------------------------------------------------------------------
        elif "bihar" in location_lower or "patna" in location_lower:
            hospitals.extend([
                {
                    "name": "AIIMS Patna – Department of Psychiatry",
                    "address": "Phulwarisharif, Patna 801507",
                    "contact_number": "+91-612-2451070",
                    "website": "https://www.aiimspatna.edu.in/psychiatry"
                },
                {
                    "name": "Patna Medical College & Hospital (PMCH) – Psychiatry",
                    "address": "Ashok Rajpath, Patna 800004",
                    "contact_number": "0612-2300080",
                    "website": "https://www.pmchpatna.in"
                },
                {
                    "name": "IGIMS – Dept. of Psychiatry",
                    "address": "Sheikhpura, Patna 800014",
                    "contact_number": "",
                    "website": "https://www.igims.org"
                },
                {
                    "name": "Nalanda Medical College & Hospital (NMCH) – Psychiatry",
                    "address": "Agamkuan, Patna 800007",
                    "contact_number": "0612-2918523 / 2631159",
                    "website": "https://www.nmchpatna.org"
                },
                {
                    "name": "Mind Hospital (Private)",
                    "address": "Progressive Colony, Bhagwat Nagar, Kumhar, Patna 800026",
                    "contact_number": "78700-03203 / 88630-41950",
                    "website": "https://www.mindhospital.in"
                }
            ])

        # -------------------------------------------------------------------
        # Andhra Pradesh
        # -------------------------------------------------------------------
        elif "andhra" in location_lower or "vizag" in location_lower or "vijayawada" in location_lower or "tirupati" in location_lower:
            hospitals.extend([
                {
                    "name": "Government Hospital for Mental Care (GHMC)",
                    "address": "Near 3-Town Police Station, Chinna Waltair, Visakhapatnam 530017",
                    "contact_number": "",
                    "website": ""
                },
                {
                    "name": "AIIMS Mangalagiri – Department of Psychiatry",
                    "address": "AIIMS MG Campus, Mangalagiri, Guntur Dist. 522503",
                    "contact_number": "08645-280021 / 94930-65718",
                    "website": "https://www.aiimsmangalagiri.edu.in"
                },
                {
                    "name": "SVIMS – Dept. of Psychiatry",
                    "address": "Sri Padmavathi Hospital, Alipiri Rd, Tirupati 517501",
                    "contact_number": "0877-2287777",
                    "website": "https://www.svimstpt.ap.nic.in"
                },
                {
                    "name": "NRI General Hospital / NRI Academy of Sciences – Psychiatry",
                    "address": "Chinakakani, Mangalagiri Rd, Guntur Dist. 522503",
                    "contact_number": "08645-230101 / 230102",
                    "website": "https://www.nrias.ac.in"
                },
                {
                    "name": "Indlas Hospitals – Vijayawada (Psychiatry & De-addiction)",
                    "address": "29-7-32, V.V. Rao St, Suryaraopet, Vijayawada 520002",
                    "contact_number": "+91-866-2432040",
                    "website": "https://www.indlashospitals.com"
                }
            ])
        else:
            hospitals = [
            {
                "name": "National Mental Health Helpline (KIRAN)",
                "address": "Available nationwide",
                "contact_number": "1800-599-0019",
                "website": "https://kiran.nimhans.ac.in"
            },
            {
                "name": "Vandrevala Foundation Helpline",
                "address": "India (24x7)",
                "contact_number": "9999 666 555",
                "website": "https://www.vandrevalafoundation.com"
            },
            {
                "name": "National Institute of Mental Health and Neurosciences (NIMHANS)",
                "address": "Hosur Road, Bengaluru, Karnataka 560029",
                "contact_number": "080-2699-5000",
                "website": "https://www.nimhans.ac.in"
            }
        ]
        return hospitals

    # -----------------------------------------------------------------------
    # Crisis Resources
    # -----------------------------------------------------------------------
    def get_crisis_resources(self) -> List[Dict[str, str]]:
        """Return a list of immediate crisis helplines and emergency resources."""
        return [
            {
                "name": "National Suicide Prevention Lifeline",
                "contact_number": "988",
                "description": "24/7 confidential support for people in distress (US-based)."
            },
            {
                "name": "KIRAN Mental Health Helpline (India)",
                "contact_number": "1800-599-0019",
                "description": "24x7 toll-free mental health support line."
            },
            {
                "name": "Vandrevala Foundation Helpline",
                "contact_number": "9999 666 555",
                "description": "Free mental health counselling service across India."
            },
            {
                "name": "Emergency Services",
                "contact_number": "100",
                "description": "Police emergency helpline (India)."
            },
            {
                "name": "Medical Emergency",
                "contact_number": "108",
                "description": "Ambulance and medical emergency helpline (India)."
            }
        ]


# ---------------------------------------------------------------------------
# Global instance
# ---------------------------------------------------------------------------
mental_health_service = MentalHealthService()
