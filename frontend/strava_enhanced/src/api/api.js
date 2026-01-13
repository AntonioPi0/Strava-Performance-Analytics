const SERVER_URL = "http://localhost:8000";

const authorize = async () => {

    // For the authorization I have to force a redirect
    // A fetch is not the correct thing

    window.location.href = SERVER_URL + "/authorization";
}

const get_activities = async() => {

    const response = await fetch(SERVER_URL + "/activities");

    const activities = await response.json();

    if(response.ok)
        console.log(activities);
    else
        throw activities;
}

const get_athlete = async() => {

    const response = await fetch(SERVER_URL + "/athlete");

    const athlete = await response.json();

    console.log(athlete)
    if(response.ok)
        console.log(response);
    else
        throw athlete;

}

const API = {
    authorize,
    // athletes
    get_stats,
    get_athlete,
    update_athlete,
    get_zones,
    // segments
    get_segment,
    get_starred_segment,
    insert_star_segment,
    explore_segments,
    get_segment_efforts,
    get_segment_effort,
    // activities
    insert_activity,
    update_activity,
    get_activities,
    get_activity,
    get_activity_laps,
    get_activity_zones,
    get_activity_kudoers,
    get_activity_comments,
    // equipment
    get_equiment,
    // routes
    get_route,
    get_routes,
    export_route_GPX,
    export_route_TCX,


}

export default API;
