const ACCOUNT_TAG = "2feffdd50a128d40f478dab1786e26b8";
const SITE_TAG = "494f063d145746a8877b5cd51a81d38f";
const PERIOD_DAYS = 90;

export async function onRequestGet({ env }) {
  const token = env.CLOUDFLARE_API_TOKEN;
  if (!token) {
    return Response.json(
      { error: "Analytics credentials are not configured." },
      { status: 503, headers: { "Cache-Control": "no-store" } }
    );
  }

  const until = new Date();
  until.setUTCHours(0, 0, 0, 0);
  until.setUTCDate(until.getUTCDate() + 1);
  const since = new Date(until);
  since.setUTCDate(since.getUTCDate() - PERIOD_DAYS);

  const query = `
    query Visits($accountTag: String!, $siteTag: String!, $since: Time!, $until: Time!) {
      viewer {
        accounts(filter: { accountTag: $accountTag }) {
          rumPageloadEventsAdaptiveGroups(
            filter: { siteTag: $siteTag, datetime_geq: $since, datetime_lt: $until }
            limit: 1
          ) {
            count
          }
        }
      }
    }
  `;

  try {
    const response = await fetch("https://api.cloudflare.com/client/v4/graphql", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        query,
        variables: {
          accountTag: ACCOUNT_TAG,
          siteTag: SITE_TAG,
          since: since.toISOString(),
          until: until.toISOString(),
        },
      }),
    });

    const result = await response.json();
    if (!response.ok || result.errors?.length) {
      return Response.json(
        { error: "Unable to load analytics." },
        { status: 502, headers: { "Cache-Control": "no-store" } }
      );
    }

    const count =
      result?.data?.viewer?.accounts?.[0]?.rumPageloadEventsAdaptiveGroups?.[0]?.count ?? 0;

    return Response.json(
      { count, periodDays: PERIOD_DAYS, updatedAt: new Date().toISOString() },
      {
        headers: {
          "Cache-Control": "public, max-age=300, s-maxage=300",
          "Access-Control-Allow-Origin": "https://skill.wangziyi.site",
        },
      }
    );
  } catch {
    return Response.json(
      { error: "Unable to load analytics." },
      { status: 502, headers: { "Cache-Control": "no-store" } }
    );
  }
}
