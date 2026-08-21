import {
    MapContainer,
    TileLayer,
    CircleMarker,
    Popup
} from "react-leaflet";

import "leaflet/dist/leaflet.css";


const RISK_COLORS = {
    LOW: "#22c55e",
    MODERATE: "#facc15",
    HIGH: "#f97316",
    CRITICAL: "#ef4444"
};


const DEFAULT_ZONES = [
    {
        id: "Zone_A",
        name: "Zone A",
        lat: 30.316,
        lng: 78.032,
        probability: 12,
        level: "LOW"
    },
    {
        id: "Zone_B",
        name: "Zone B",
        lat: 30.318,
        lng: 78.036,
        probability: 34,
        level: "MODERATE"
    },
    {
        id: "Zone_C",
        name: "Zone C",
        lat: 30.320,
        lng: 78.040,
        probability: 61,
        level: "HIGH"
    },
    {
        id: "Zone_D",
        name: "Zone D",
        lat: 30.314,
        lng: 78.039,
        probability: 8,
        level: "LOW"
    },
    {
        id: "Zone_E",
        name: "Zone E",
        lat: 30.312,
        lng: 78.034,
        probability: 26,
        level: "MODERATE"
    },
    {
        id: "Zone_F",
        name: "Zone F",
        lat: 30.310,
        lng: 78.038,
        probability: 18,
        level: "LOW"
    }
];


function MineMap({
    result
}) {

    const zones = DEFAULT_ZONES.map(
        zone => {

            if (
                result &&
                zone.id ===
                    result.zone_id
            ) {

                return {
                    ...zone,

                    probability:
                        result
                            .risk
                            .risk_percent,

                    level:
                        result
                            .risk
                            .risk_level,

                    sensorStatus:
                        result
                            .risk
                            .sensor_status,

                    topFactors:
                        result
                            .risk
                            .top_factors,

                    actions:
                        result
                            .risk
                            .recommended_actions
                };
            }

            return zone;
        }
    );


    return (

        <section className="map-panel">

            <div className="map-heading">

                <div>

                    <p className="eyebrow">
                        GEOSPATIAL RISK
                    </p>

                    <h2>
                        Mine Risk Map
                    </h2>

                    <p className="muted">
                        Zone-wise rockfall
                        probability and alert status.
                    </p>

                </div>

            </div>


            <div className="mine-map">

                <MapContainer
                    center={[
                        30.316,
                        78.036
                    ]}
                    zoom={15}
                    scrollWheelZoom={true}
                    style={{
                        height: "500px",
                        width: "100%"
                    }}
                >

                    <TileLayer
                        attribution={
                            '&copy; OpenStreetMap contributors'
                        }
                        url={
                            "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                        }
                    />


                    {
                        zones.map(
                            zone => (

                                <CircleMarker
                                    key={
                                        zone.id
                                    }

                                    center={[
                                        zone.lat,
                                        zone.lng
                                    ]}

                                    radius={
                                        18
                                        +
                                        (
                                            Number(
                                                zone.probability
                                            )
                                            / 10
                                        )
                                    }

                                    pathOptions={{
                                        color:
                                            RISK_COLORS[
                                                zone.level
                                            ],

                                        fillColor:
                                            RISK_COLORS[
                                                zone.level
                                            ],

                                        fillOpacity:
                                            0.72,

                                        weight: 3
                                    }}
                                >

                                    <Popup>

                                        <div
                                            className="map-popup"
                                        >

                                            <h3>
                                                {
                                                    zone.name
                                                }
                                            </h3>

                                            <p>
                                                <strong>
                                                    Risk:
                                                </strong>
                                                {" "}
                                                {
                                                    Number(
                                                        zone.probability
                                                    ).toFixed(1)
                                                }%
                                            </p>

                                            <p>
                                                <strong>
                                                    Level:
                                                </strong>
                                                {" "}
                                                {
                                                    zone.level
                                                }
                                            </p>


                                            {
                                                zone.sensorStatus && (

                                                    <p>
                                                        <strong>
                                                            Sensor:
                                                        </strong>
                                                        {" "}
                                                        {
                                                            zone.sensorStatus
                                                        }
                                                    </p>
                                                )
                                            }


                                            {
                                                zone.topFactors &&
                                                zone.topFactors.length > 0 && (

                                                    <>
                                                        <strong>
                                                            Top Factors
                                                        </strong>

                                                        <ul>

                                                            {
                                                                zone.topFactors
                                                                    .slice(
                                                                        0,
                                                                        3
                                                                    )
                                                                    .map(
                                                                        (
                                                                            factor,
                                                                            index
                                                                        ) => (

                                                                            <li
                                                                                key={
                                                                                    index
                                                                                }
                                                                            >
                                                                                {
                                                                                    factor.label
                                                                                }
                                                                            </li>
                                                                        )
                                                                    )
                                                            }

                                                        </ul>
                                                    </>
                                                )
                                            }


                                            {
                                                zone.actions &&
                                                zone.actions.length > 0 && (

                                                    <>
                                                        <strong>
                                                            Recommended
                                                        </strong>

                                                        <p>
                                                            {
                                                                zone.actions[0]
                                                            }
                                                        </p>
                                                    </>
                                                )
                                            }

                                        </div>

                                    </Popup>

                                </CircleMarker>
                            )
                        )
                    }

                </MapContainer>

            </div>


            <div className="map-legend">

                {
                    Object.entries(
                        RISK_COLORS
                    ).map(
                        ([
                            level,
                            color
                        ]) => (

                            <div
                                key={
                                    level
                                }
                                className="legend-item"
                            >

                                <span
                                    style={{
                                        background:
                                            color
                                    }}
                                />

                                {
                                    level
                                }

                            </div>
                        )
                    )
                }

            </div>

        </section>
    );
}


export default MineMap;