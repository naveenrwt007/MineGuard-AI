import {
    useEffect,
    useState
} from "react";

import "./App.css";

import {
    checkBackendHealth,
    multimodalPredict
} from "./services/api";

import AnalysisForm
    from "./components/AnalysisForm";

import MineMap
    from "./components/MineMap";

function App() {

    const [
        backendStatus,
        setBackendStatus
    ] = useState("CHECKING");

    const [
        loading,
        setLoading
    ] = useState(false);

    const [
        error,
        setError
    ] = useState("");

    const [
        result,
        setResult
    ] = useState(null);


    useEffect(() => {

        async function checkHealth() {

            try {

                const health =
                    await checkBackendHealth();

                if (
                    health.status
                    === "healthy"
                ) {
                    setBackendStatus(
                        "ONLINE"
                    );
                }

            } catch {

                setBackendStatus(
                    "OFFLINE"
                );
            }
        }

        checkHealth();

    }, []);


    async function handleAnalyze(
        sensorData,
        crackImage,
        beforeImage,
        afterImage
    ) {

        setLoading(true);
        setError("");

        try {

            const response =
                await multimodalPredict(
                    sensorData,
                    crackImage,
                    beforeImage,
                    afterImage
                );

            console.log(
                "MineGuard result:",
                response
            );

            setResult(
                response
            );

        } catch (err) {

            console.error(err);

            setError(
                err.message
            );

        } finally {

            setLoading(false);
        }
    }


    const risk = result?.risk;

    const vision =
        result?.vision;

    const currentRiskPercent =
        risk?.risk_percent ?? 61;

    const currentRiskLevel =
        risk?.risk_level ?? "HIGH";

    const crackPercent =
        vision?.crack
            ?.crack_percent ?? 88;

    const surfacePercent =
        vision?.surface_change
            ?.surface_change_percent
            ?? 12.7;

    const surfaceLevel =
        vision?.surface_change
            ?.change_level
            ?? "MODERATE CHANGE";


    return (

        <div className="app">

            {/* HEADER */}

            <header className="header">

                <div>

                    <h1>
                        MineGuard AI
                    </h1>

                    <p>
                        AI-Powered Rockfall
                        Early Warning System
                    </p>

                </div>


                <div
                    className={
                        `status ${
                            backendStatus
                                .toLowerCase()
                        }`
                    }
                >

                    <span
                        className="status-dot"
                    />

                    Backend:
                    {" "}
                    {backendStatus}

                </div>

            </header>


            <main className="dashboard">

                {/* HERO */}

                <section
                    className="hero-card"
                >

                    <div>

                        <p className="eyebrow">
                            MINE STATUS
                        </p>

                        <h2>
                            Monitoring Active
                        </h2>

                        <p className="muted">
                            Multimodal AI surveillance
                            for open-pit slope stability.
                        </p>

                    </div>


                    <div
                        className="system-badge"
                    >
                        AI SYSTEM ACTIVE
                    </div>

                </section>


                {/* MINE ZONES */}

                <section>

                    <div
                        className="section-heading"
                    >

                        <div>

                            <p className="eyebrow">
                                LIVE MONITORING
                            </p>

                            <h2>
                                Mine Zones
                            </h2>

                        </div>

                    </div>


                    <div
                        className="zone-grid"
                    >

                        <ZoneCard
                            zone="Zone A"
                            level="LOW"
                            probability={12}
                        />

                        <ZoneCard
                            zone="Zone B"
                            level="MODERATE"
                            probability={34}
                        />

                        <ZoneCard
                            zone="Zone C"
                            level={
                                currentRiskLevel
                            }
                            probability={
                                currentRiskPercent
                            }
                        />

                        <ZoneCard
                            zone="Zone D"
                            level="LOW"
                            probability={8}
                        />

                    </div>

                </section>

                {/* MINE RISK MAP */}
                <MineMap
                    result={result}
                />

                {/* SENSOR + VISION */}

                <section
                    className="content-grid"
                >

                    <div className="panel">

                        <p className="eyebrow">
                            SENSOR NETWORK
                        </p>

                        <h2>
                            Environmental
                            Monitoring
                        </h2>


                        <div
                            className="metric-grid"
                        >

                            <Metric
                                label="24h Rainfall"
                                value={
                                    result
                                        ? result
                                            .fusion
                                            ? "LIVE"
                                            : "165"
                                        : "150.2"
                                }
                                unit={
                                    result
                                        ? ""
                                        : "mm"
                                }
                            />

                            <Metric
                                label="Pore Pressure"
                                value={
                                    result
                                        ? "LIVE"
                                        : "195.1"
                                }
                                unit={
                                    result
                                        ? ""
                                        : "kPa"
                                }
                            />

                            <Metric
                                label="Displacement"
                                value={
                                    result
                                        ? "LIVE"
                                        : "0.139"
                                }
                                unit={
                                    result
                                        ? ""
                                        : "mm/h"
                                }
                            />

                            <Metric
                                label="Rock Strain"
                                value={
                                    result
                                        ? "LIVE"
                                        : "320"
                                }
                                unit={
                                    result
                                        ? ""
                                        : "με"
                                }
                            />

                        </div>

                    </div>


                    <div className="panel">

                        <p className="eyebrow">
                            COMPUTER VISION
                        </p>

                        <h2>
                            Visual Evidence
                        </h2>


                        <div
                            className="metric-grid"
                        >

                            <Metric
                                label="Crack Score"
                                value={
                                    Number(
                                        crackPercent
                                    ).toFixed(1)
                                }
                                unit="%"
                            />

                            <Metric
                                label="Surface Change"
                                value={
                                    Number(
                                        surfacePercent
                                    ).toFixed(1)
                                }
                                unit="%"
                            />

                        </div>


                        <div
                            className="vision-status"
                        >

                            <span>
                                Temporal Analysis
                            </span>

                            <strong>
                                {surfaceLevel}
                            </strong>

                        </div>

                    </div>

                </section>


                {/* REAL ANALYSIS RESULT */}

                {
                    result &&
                    <AnalysisResult
                        result={result}
                    />
                }


                {/* ERROR */}

                {
                    error &&
                    <div
                        className="error-box"
                    >
                        {error}
                    </div>
                }


                {/* ANALYSIS FORM */}

                <AnalysisForm
                    onAnalyze={
                        handleAnalyze
                    }
                    loading={
                        loading
                    }
                />


                {/* FALLBACK ALERT */}

                {
                    !result &&
                    <section
                        className="alert-panel"
                    >

                        <div>

                            <p className="eyebrow">
                                ACTIVE ALERT
                            </p>

                            <h2>
                                Zone C requires
                                attention
                            </h2>

                            <p>
                                Elevated rainfall,
                                pore pressure and
                                visual evidence have
                                increased the predicted
                                rockfall risk.
                            </p>

                        </div>


                        <div
                            className="alert-priority"
                        >
                            P2
                        </div>

                    </section>
                }

            </main>

        </div>
    );
}


function AnalysisResult({
    result
}) {

    const risk =
        result.risk;

    const factors =
        risk.top_factors || [];

    const actions =
        risk.recommended_actions
        || [];

    const alert =
        risk.alert;


    return (

        <section
            className="result-panel"
        >

            <div
                className="result-top"
            >

                <div>

                    <p className="eyebrow">
                        AI ASSESSMENT
                    </p>

                    <h2>
                        {result.zone_id}
                    </h2>

                    <p className="muted">
                        Multimodal rockfall
                        assessment completed.
                    </p>

                </div>


                <div
                    className={
                        `result-risk ${
                            risk.risk_level
                                .toLowerCase()
                        }`
                    }
                >

                    <span>
                        {
                            risk.risk_level
                        }
                    </span>

                    <strong>
                        {
                            risk.risk_percent
                        }%
                    </strong>

                </div>

            </div>


            <div
                className="result-grid"
            >

                <div
                    className="result-card"
                >

                    <h3>
                        Why is this zone risky?
                    </h3>


                    {
                        factors.length > 0
                            ? factors.map(
                                (
                                    factor,
                                    index
                                ) => (

                                    <div
                                        className="factor-row"
                                        key={
                                            factor.feature
                                            || index
                                        }
                                    >

                                        <span>
                                            {
                                                factor.label
                                            }
                                        </span>

                                        <strong>
                                            {
                                                Number(
                                                    factor
                                                        .shap_value
                                                ).toFixed(
                                                    4
                                                )
                                            }
                                        </strong>

                                    </div>
                                )
                            )

                            : (
                                <p className="muted">
                                    No positive
                                    SHAP factors
                                    returned.
                                </p>
                            )
                    }

                </div>


                <div
                    className="result-card"
                >

                    <h3>
                        Recommended Actions
                    </h3>

                    <ul
                        className="action-list"
                    >

                        {
                            actions.map(
                                (
                                    action,
                                    index
                                ) => (

                                    <li
                                        key={
                                            index
                                        }
                                    >
                                        {action}
                                    </li>
                                )
                            )
                        }

                    </ul>

                </div>

            </div>


            <div
                className="result-details"
            >

                <Metric
                    label="Sensor Status"
                    value={
                        risk.sensor_status
                    }
                />

                <Metric
                    label="Crack Evidence"
                    value={
                        result
                            .vision
                            .crack
                            .crack_percent
                            .toFixed(1)
                    }
                    unit="%"
                />

                <Metric
                    label="Surface Change"
                    value={
                        result
                            .vision
                            .surface_change
                            .surface_change_percent
                            .toFixed(1)
                    }
                    unit="%"
                />

                <Metric
                    label="Changed Area"
                    value={
                        result
                            .vision
                            .surface_change
                            .changed_area_percent
                            .toFixed(2)
                    }
                    unit="%"
                />

            </div>


            {
                alert?.alert &&
                <div
                    className="result-alert"
                >

                    <div>

                        <p className="eyebrow">
                            ACTIVE ALERT
                        </p>

                        <strong>
                            {
                                alert.message
                            }
                        </strong>

                    </div>


                    <div
                        className="alert-priority"
                    >
                        {
                            alert.priority
                        }
                    </div>

                </div>
            }

        </section>
    );
}


function ZoneCard({
    zone,
    level,
    probability
}) {

    return (

        <div
            className={
                `zone-card ${
                    level.toLowerCase()
                }`
            }
        >

            <div className="zone-header">

                <h3>
                    {zone}
                </h3>

                <span
                    className="risk-label"
                >
                    {level}
                </span>

            </div>


            <div
                className="risk-number"
            >
                {
                    Number(
                        probability
                    ).toFixed(1)
                }%
            </div>


            <p>
                Rockfall Risk
            </p>


            <div className="progress">

                <div
                    className="progress-fill"
                    style={{
                        width:
                            `${Math.min(
                                Number(
                                    probability
                                ),
                                100
                            )}%`
                    }}
                />

            </div>

        </div>
    );
}


function Metric({
    label,
    value,
    unit
}) {

    return (

        <div className="metric">

            <span>
                {label}
            </span>

            <strong>

                {value}

                {
                    unit &&
                    <small>
                        {" "}
                        {unit}
                    </small>
                }

            </strong>

        </div>
    );
}


export default App;