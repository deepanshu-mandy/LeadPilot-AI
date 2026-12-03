
import re


def normalize_text(text):
    """Normalize text for consistent keyword matching."""
    return re.sub(
        r"[^a-z0-9\s]",
        " ",
        str(text).lower()
    ).strip()


def keyword_match(text, keywords):
    text = normalize_text(text)

    keywords = [
        normalize_text(k)
        for k in keywords
        if str(k).strip()
    ]

    if not keywords:
        return 0

    matches = sum(
        1 for keyword in keywords
        if re.search(
            r"\b" + re.escape(keyword) + r"\b",
            text
        )
    )

    return matches / len(keywords)


def calculate_lead_score(
    role,
    industry,
    company_size,
    prospect_context,
    product,
    target_roles,
    target_industries,
    min_size,
    max_size
):
    role = normalize_text(role)
    industry = normalize_text(industry)

    # 1. Role relevance: 30 points

    sales_roles = [
        "head of sales",
        "sales director",
        "vp sales",
        "vice president sales",
        "business development",
        "sdr",
        "bdr",
        "account executive",
        "revenue"
    ]

    management_roles = [
        "head",
        "director",
        "vp",
        "vice president",
        "chief",
        "founder"
    ]

    normalized_targets = [
        normalize_text(r)
        for r in target_roles
    ]

    target_sales_roles = any(
        target in sales_roles
        or target in management_roles
        for target in normalized_targets
    )

    is_sales_role = any(
        re.search(
            r"\b" + re.escape(term) + r"\b",
            role
        )
        for term in sales_roles
    )

    is_management_role = any(
        re.search(
            r"\b" + re.escape(term) + r"\b",
            role
        )
        for term in management_roles
    )

    if is_sales_role and target_sales_roles:
        role_score = 30
    elif is_management_role and is_sales_role:
        role_score = 30
    elif is_management_role and target_sales_roles:
        role_score = 10
    else:
        role_score = 0

    # 2. Industry relevance: 25 points

    industry_aliases = {
        "saas": ["saas"],
        "it services": [
            "it services",
            "information technology services"
        ],
        "fintech": ["fintech", "financial technology"],
        "software": ["software"],
        "technology": ["technology"]
    }

    normalized_industries = [
        normalize_text(i)
        for i in target_industries
    ]

    target_industry_terms = set()

    for target in normalized_industries:
        target_industry_terms.add(target)

        for key, aliases in industry_aliases.items():
            if target == key:
                target_industry_terms.update(aliases)

    industry_score = 0

    if any(
        re.search(
            r"\b" + re.escape(term) + r"\b",
            industry
        )
        for term in target_industry_terms
    ):
        industry_score = 25

    # 3. Company size fit: 20 points

    if min_size <= company_size <= max_size:
        size_score = 20
    elif company_size > 0:
        size_score = 10
    else:
        size_score = 0

    # 4. Business need alignment: 25 points

    product_keywords = [
        word
        for word in normalize_text(product).split()
        if len(word) > 3
    ]

    need_score = round(
        keyword_match(
            prospect_context,
            product_keywords
        ) * 25
    )

    # Final score

    total = (
        role_score +
        industry_score +
        size_score +
        need_score
    )

    total = min(100, max(0, total))

    priority = (
        "High" if total >= 80
        else "Medium" if total >= 50
        else "Low"
    )

    breakdown = {
        "Role Relevance": role_score,
        "Industry Relevance": industry_score,
        "Company Size Fit": size_score,
        "Business Need": need_score
    }

    return total, priority, breakdown


def calculate_icp_match(score):
    return score
