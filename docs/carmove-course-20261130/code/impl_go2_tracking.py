        with self.model_lock:
            from person_tracker import Tracker
            if self.reset_tracker:
                self.tracker = Tracker(frame_rate=5)
                self.reset_tracker = False
            detections, crops = [], []
            observed = self.detector.detect(image)
            for detection in self.tracker.update(observed, image.shape):
                try:
                    box = self.clip_box(detection['bbox'], image)
                except ValueError:
                    continue
                x1, y1, x2, y2 = box
                detections.append((detection, box))
                crops.append(image[y1:y2, x1:x2])
            if score_kind == 'color_fraction':
                for detection, box in detections:
                    score, region = color_fraction(image, box, target_info['color'])
                    candidates.append({'bbox': box, 'track_id': detection['track_id'],
                        'score': score, 'similarity': score, 'color_fraction': score,
                        'score_kind': score_kind, 'upper_body_bbox': region,
                        'detection_confidence': float(detection['confidence'])})
            else:
                embeddings = self.extractor.embed_many(crops)
