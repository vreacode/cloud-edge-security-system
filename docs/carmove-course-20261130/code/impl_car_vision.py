            parking_events = []
            if parking_tracker is not None and parking_rule is not None:
                parking_detections = []
                if det is not None and len(det):
                    for *xyxy, conf, cls in det:
                        parking_detections.append(
                            Detection(
                                predictor.names[int(cls)],
                                float(conf),
                                tuple(float(value) for value in xyxy),
                            )
                        )
                frame_timestamp = time.time()
                tracked = parking_tracker.update(frame_timestamp, parking_detections)
                parking_events = parking_rule.update(frame_timestamp, tracked, (im0.shape[1], im0.shape[0]))
                events.extend(
                    (event.event_type, event.confidence, [int(value) for value in event.bbox])
                    for event in parking_events
                )

            if events:
